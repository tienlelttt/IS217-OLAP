"""Offline checks against model metadata and the complete CSV; no SQL/SSAS server."""
from pathlib import Path
import collections
import csv
import sqlite3
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "Source/SSAS_Startup_Cube/StartupSurvival_SSAS/StartupSurvival_SSAS"
S = {"s": "http://schemas.microsoft.com/analysisservices/2003/engine",
     "xs": "http://www.w3.org/2001/XMLSchema"}
MSPROP = "{urn:schemas-microsoft-com:xml-msprop}"


class HierarchyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "Data/Processed/startup_survival_cleaned.csv").open(
                encoding="utf-8-sig", newline="") as stream:
            cls.rows = list(csv.DictReader(stream))
        cls.dims = {p.stem: ET.parse(p).getroot() for p in MODEL.glob("*.dim")}
        cls.cube = ET.parse(MODEL / "Startup Cube.cube").getroot()
        cls.dsv = ET.parse(MODEL / "StartupSurvival_DSV.dsv").getroot()
        cls.expressions = {}
        cls.columns = {}
        for table in cls.dsv.findall(".//xs:element", S):
            sequence = table.find("xs:complexType/xs:sequence", S)
            if sequence is None:
                continue
            cls.columns[table.get("name")] = {c.get("name") for c in sequence}
            for column in sequence:
                expression = column.get(MSPROP + "ComputedColumnExpression")
                if expression:
                    cls.expressions[(table.get("name"), column.get("name"))] = expression
        cls.sql = sqlite3.connect(":memory:")
        cls.sql.execute("CREATE TABLE industry (industry_key INTEGER, industry TEXT)")
        cls.sql.execute("CREATE TABLE time_data (time_key INTEGER, founding_year INTEGER)")
        industries = sorted({r["industry"] for r in cls.rows})
        cls.sql.executemany("INSERT INTO industry VALUES (?,?)",
                           [(i, name) for i, name in enumerate(industries, 1)] +
                           [(-1, "Unknown Industry"), (101, "climate_tech"), (102, None)])
        cls.sql.executemany("INSERT INTO time_data VALUES (?,?)",
                           [(y, y) for y in range(2007, 2023)] + [(-1, 0), (100, None)])

    @classmethod
    def tearDownClass(cls):
        cls.sql.close()

    def evaluate(self, table, column, relation):
        # The new expressions use CASE/CAST, common to SQL Server and SQLite.
        expression = self.expressions[(table, column)]
        return self.sql.execute(f"SELECT {expression} FROM {relation}").fetchall()

    def test_bindings_relationship_graphs_and_new_hierarchies(self):
        expected = {
            "Dim_Outcome": ("Outcome Breakdown", ["Outcome Status", "Outcome Detail"]),
            "Dim_Industry": ("Industry Breakdown", ["Analysis Sector", "Industry Key"]),
            "Dim_Time": ("Founding Cohorts", ["Founding Period", "Founding Year"]),
        }
        for name, dim in self.dims.items():
            with self.subTest(dimension=name):
                attrs = {a.findtext("s:ID", namespaces=S): a
                         for a in dim.findall("s:Attributes/s:Attribute", S)}
                self.assertEqual(len(attrs), len(dim.findall("s:Attributes/s:Attribute", S)))
                graph = {}
                for ident, attr in attrs.items():
                    graph[ident] = [r.findtext("s:AttributeID", namespaces=S)
                                    for r in attr.findall("s:AttributeRelationships/s:AttributeRelationship", S)]
                    self.assertTrue(set(graph[ident]) <= attrs.keys())
                    for source in attr.findall(".//s:Source", S):
                        table = source.findtext("s:TableID", namespaces=S)
                        column = source.findtext("s:ColumnID", namespaces=S)
                        if table:
                            self.assertIn(column, self.columns[table])
                key = next(k for k, a in attrs.items()
                           if a.findtext("s:Usage", namespaces=S) == "Key")
                def visit(node, stack):
                    self.assertNotIn(node, stack, "Cyclic attribute relationships")
                    seen = {node}
                    for parent in graph[node]:
                        seen |= visit(parent, stack | {node})
                    return seen
                self.assertEqual(visit(key, set()), set(attrs))
                if name in expected:
                    hierarchy_id, levels = expected[name]
                    h = next(h for h in dim.findall("s:Hierarchies/s:Hierarchy", S)
                             if h.findtext("s:ID", namespaces=S) == hierarchy_id)
                    self.assertEqual([l.findtext("s:SourceAttributeID", namespaces=S)
                                      for l in h.findall("s:Levels/s:Level", S)], levels)
                    for parent, child in zip(levels, levels[1:]):
                        self.assertIn(parent, graph[child])

    def test_outcome_status_and_detail(self):
        attr_detail = next(a for a in self.dims["Dim_Outcome"].findall("s:Attributes/s:Attribute", S)
                           if a.findtext("s:ID", namespaces=S) == "Outcome Detail")
        self.assertEqual(attr_detail.findtext("s:KeyColumns/s:KeyColumn/s:Source/s:ColumnID", namespaces=S),
                         "outcome_detail")
        self.assertEqual(attr_detail.findtext("s:NameColumn/s:Source/s:ColumnID", namespaces=S),
                         "outcome_detail")

        attr_status = next(a for a in self.dims["Dim_Outcome"].findall("s:Attributes/s:Attribute", S)
                           if a.findtext("s:ID", namespaces=S) == "Outcome Status")
        self.assertEqual(attr_status.findtext("s:KeyColumns/s:KeyColumn/s:Source/s:ColumnID", namespaces=S),
                         "outcome_status")

        # Evaluate derived status and detail on all source rows
        by_status = collections.defaultdict(set)
        by_detail_count = collections.Counter()
        status_counts = collections.Counter()
        for row in self.rows:
            status = "Failed" if row["outcome"] == "failed" else "Survived"
            detail = row["failure_reason"] if row["outcome"] == "failed" else row["outcome"]
            by_status[status].add(detail)
            by_detail_count[detail] += 1
            status_counts[status] += 1

        self.assertEqual(status_counts["Failed"], 31587)
        self.assertEqual(status_counts["Survived"], 16413)
        self.assertEqual(by_status["Survived"], {"acquired", "ipo", "still_operating"})
        self.assertEqual(len(by_status["Failed"]), 8)
        self.assertEqual(by_detail_count["acquired"], 1971)
        self.assertEqual(by_detail_count["ipo"], 10)
        self.assertEqual(by_detail_count["still_operating"], 14432)

    def test_sector_cases_unknown_and_unmapped(self):
        code = self.expressions[("dbo_Dim_Industry", "sector_code")]
        name = self.expressions[("dbo_Dim_Industry", "sector_name")]
        result = {industry: (c, n) for industry, c, n in self.sql.execute(
            f"SELECT industry,{code},{name} FROM industry")}
        self.assertEqual(result["Unknown Industry"], (0, "Unknown"))
        self.assertEqual(result[None], (0, "Unknown"))
        self.assertEqual(result["climate_tech"], (99, "Unmapped"))
        counts = collections.Counter(result[r["industry"]][0] for r in self.rows)
        self.assertEqual(counts, {10: 23074, 20: 10148, 30: 14778})
        name_by_code = collections.defaultdict(set)
        for c, n in result.values():
            name_by_code[c].add(n)
        self.assertTrue(all(len(names) == 1 for names in name_by_code.values()))

    def test_period_cases_boundaries_unknown_and_source_counts(self):
        code = self.expressions[("dbo_Dim_Time", "founding_period_code")]
        name = self.expressions[("dbo_Dim_Time", "founding_period_name")]
        result = {year: (c, n) for year, c, n in self.sql.execute(
            f"SELECT founding_year,{code},{name} FROM time_data")}
        for year, expected in {2007:9999,2008:2008,2012:2008,2013:2013,
                               2017:2013,2018:2018,2021:2018,2022:9999,0:0,None:0}.items():
            with self.subTest(year=year):
                self.assertEqual(result[year][0], expected)
        self.assertEqual(result[0][1], "Unknown")
        self.assertEqual(result[2022][1], "Outside study range")
        counts = collections.Counter(result[int(r["founding_year"])][0] for r in self.rows)
        self.assertEqual(counts, {2008:16965,2013:17351,2018:13684})

    def test_full_source_outcome_rollups_and_parent_share_with_filters(self):
        self.assertEqual(len(self.rows), 48000)
        self.assertEqual(len({r["startup_id"] for r in self.rows}), 48000)
        groups = collections.Counter(r["outcome"] for r in self.rows)
        self.assertEqual(groups, {"failed":31587,"still_operating":14432,
                                  "acquired":1971,"ipo":10})
        for industry in [None] + sorted({r["industry"] for r in self.rows}):
            rows = [r for r in self.rows if industry is None or r["industry"] == industry]
            children = collections.Counter((r["outcome"], r["failure_reason"]) for r in rows)
            parents = collections.Counter(r["outcome"] for r in rows)
            self.assertEqual(sum(parents.values()), len(rows))
            for parent, parent_count in parents.items():
                siblings = [n for (o, reason), n in children.items() if o == parent]
                self.assertEqual(sum(siblings), parent_count)
                self.assertAlmostEqual(sum(n / parent_count for n in siblings), 1.0)
        self.assertEqual(sum(int(r["failed"]) for r in self.rows), 31587)
        self.assertEqual(sum(int(r["survived_5y"]) for r in self.rows), 24334)
        self.assertAlmostEqual(sum(float(r["total_raised_usd"]) for r in self.rows),
                               77163873000.0)

    def test_current_mdx_excel_metadata_and_fact_granularity(self):
        time = self.dims["Dim_Time"]
        hierarchy_ids = {h.findtext("s:ID", namespaces=S)
                         for h in time.findall("s:Hierarchies/s:Hierarchy", S)}
        self.assertEqual(hierarchy_ids, {"Founding Cohorts"})
        cd = next(d for d in self.cube.findall("s:Dimensions/s:Dimension", S)
                  if d.findtext("s:ID", namespaces=S) == "Dim_Time")
        cube_hierarchies = {h.findtext("s:HierarchyID", namespaces=S)
                            for h in cd.findall("s:Hierarchies/s:Hierarchy", S)}
        self.assertEqual(cube_hierarchies, {"Founding Cohorts"})
        for d in self.cube.findall("s:Dimensions/s:Dimension", S):
            ident = d.findtext("s:DimensionID", namespaces=S)
            attrs = {a.findtext("s:ID", namespaces=S)
                     for a in self.dims[ident].findall("s:Attributes/s:Attribute", S)}
            self.assertTrue({a.findtext("s:AttributeID", namespaces=S)
                             for a in d.findall("s:Attributes/s:Attribute", S)} <= attrs)
        self.assertEqual(len(self.cube.findall(
            "s:MeasureGroups/s:MeasureGroup/s:Dimensions/s:Dimension", S)), 6)
        xlsx_files = [p for p in (ROOT/"Source/SSAS_Startup_Cube/Query/Pivot Excel").glob("*.xlsx") if not p.name.startswith("~$")]
        self.assertEqual(len(xlsx_files), 15)
        for book in xlsx_files:
            with zipfile.ZipFile(book) as archive:
                self.assertIsNone(archive.testzip())

    def test_named_calculation_and_measure_cleanup(self):
        self.assertNotIn("time_span_desc", self.columns["dbo_Dim_Time"])
        self.assertNotIn("burn_to_runway_ratio", self.columns["dbo_Fact_Startup"])
        hidden = {
            measure.findtext("s:ID", namespaces=S)
            for measure in self.cube.findall(".//s:MeasureGroups/s:MeasureGroup/s:Measures/s:Measure", S)
            if measure.findtext("s:Visible", namespaces=S) == "false"
        }
        self.assertTrue({
            "Monthly Burn Rate", "Runway Months", "n Cofounders", "Pivots",
            "Years To Outcome", "Product Market Fit Score", "Unit Economics Score",
            "Marketing Effectiveness", "Cofounder Conflict", "Team Completeness",
        } <= hidden)
        script = "\n".join(self.cube.itertext())
        self.assertIn("[Measures].[Failed] / [Measures].[Fact Startup Count]", script)
        self.assertNotIn("[Measures].[Failure Reason Share %]", script)
        self.assertNotIn("[Measures].[Avg Pivots]", script)
        self.assertNotIn("[Measures].[Avg Marketing Effectiveness]", script)


if __name__ == "__main__":
    unittest.main(verbosity=2)
