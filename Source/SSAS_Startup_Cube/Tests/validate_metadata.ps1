param([string]$ModelPath = '')
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($ModelPath)) {
    $ModelPath = Join-Path (Split-Path $PSScriptRoot -Parent) 'StartupSurvival_SSAS\StartupSurvival_SSAS'
}
$assembly = [Reflection.Assembly]::LoadWithPartialName('Microsoft.AnalysisServices')
if ($null -eq $assembly) { throw 'Microsoft.AnalysisServices AMO is required; use Windows PowerShell 5.1 on a machine with SSAS tooling.' }

function Read-AmoObject([string]$Name, [string]$TypeName) {
    if ($Name.EndsWith('.partitions')) {
        # The project stores a partial Cube/MeasureGroup document. Supply the
        # names from IDs in memory before AMO reads it; the source is untouched.
        [xml]$partitionXml = Get-Content -LiteralPath (Join-Path $ModelPath $Name) -Raw
        $ns = New-Object Xml.XmlNamespaceManager($partitionXml.NameTable)
        $ns.AddNamespace('s','http://schemas.microsoft.com/analysisservices/2003/engine')
        foreach ($node in $partitionXml.SelectNodes('/s:Cube | /s:Cube/s:MeasureGroups/s:MeasureGroup',$ns)) {
            if ($null -eq $node.SelectSingleNode('s:Name',$ns)) {
                $idNode = $node.SelectSingleNode('s:ID',$ns)
                $nameNode = $partitionXml.CreateElement('Name',$ns.LookupNamespace('s'))
                $nameNode.InnerText = $idNode.InnerText
                $node.InsertAfter($nameNode,$idNode) | Out-Null
            }
        }
        $reader = [Xml.XmlReader]::Create((New-Object IO.StringReader($partitionXml.OuterXml)))
    } else { $reader = [Xml.XmlReader]::Create((Join-Path $ModelPath $Name)) }
    try {
        $obj = New-Object $TypeName
        return [Microsoft.AnalysisServices.Utils]::Deserialize($reader,$obj)
    } catch { throw ($Name + ': ' + $_.Exception.Message) }
    finally { $reader.Close() }
}
$db = Read-AmoObject 'StartupSurvival_SSAS.database' 'Microsoft.AnalysisServices.Database'
$db.DataSources.Add((Read-AmoObject 'StartupSurvival_DW.ds' 'Microsoft.AnalysisServices.RelationalDataSource')) | Out-Null
$dsv = Read-AmoObject 'StartupSurvival_DSV.dsv' 'Microsoft.AnalysisServices.DataSourceView'
$db.DataSourceViews.Add($dsv) | Out-Null
foreach ($file in Get-ChildItem -LiteralPath $ModelPath -Filter '*.dim' -File) {
    $db.Dimensions.Add((Read-AmoObject $file.Name 'Microsoft.AnalysisServices.Dimension')) | Out-Null
}
$cube = Read-AmoObject 'Startup Cube.cube' 'Microsoft.AnalysisServices.Cube'
$partitions = Read-AmoObject 'Startup Cube.partitions' 'Microsoft.AnalysisServices.Cube'
foreach ($group in $partitions.MeasureGroups) {
    foreach ($part in $group.Partitions) { $cube.MeasureGroups[$group.ID].Partitions.Add($part.Clone()) | Out-Null }
}
$db.Cubes.Add($cube) | Out-Null

if ($db.Dimensions['Dim_Outcome'].Attributes['Outcome Detail'].KeyColumns.Count -ne 1) { throw 'Outcome Detail must use the unique outcome_detail key.' }
foreach ($spec in @(
    @('Dim_Outcome','Outcome Breakdown'),
    @('Dim_Industry','Industry Breakdown'),
    @('Dim_Time','Founding Cohorts'))) {
    if ($null -eq $db.Dimensions[$spec[0]].Hierarchies[$spec[1]]) { throw "Missing dimension hierarchy: $spec" }
    if ($null -eq $cube.Dimensions[$spec[0]].Hierarchies[$spec[1]]) { throw "Missing cube hierarchy: $spec" }
}
if ($cube.Dimensions['Dim_Time'].Hierarchies['Hierarchy'].Visible) { throw 'Legacy hierarchy should be hidden, not removed.' }
if (-not $cube.Dimensions['Dim_Time'].Hierarchies['Hierarchy'].Enabled) { throw 'Legacy hierarchy must remain enabled for existing MDX/Excel.' }
foreach ($spec in @(
    @('dbo_Dim_Industry','sector_code'),@('dbo_Dim_Industry','sector_name'),
    @('dbo_Dim_Time','founding_period_code'),@('dbo_Dim_Time','founding_period_name'))) {
    if ($null -eq $dsv.Schema.Tables[$spec[0]].Columns[$spec[1]]) { throw "Missing DSV column: $spec" }
}

# Attach an offline Server so AMO can resolve object ancestry during validation.
# No Server.Connect, Update, Deploy or Process calls.
$offlineServer = New-Object Microsoft.AnalysisServices.Server
$offlineServer.Databases.Add($db) | Out-Null
$errors = New-Object Microsoft.AnalysisServices.ValidationErrorCollection
$method = $db.GetType().GetMethods([Reflection.BindingFlags]'Instance,Public,NonPublic') |
    Where-Object { $_.Name -eq 'Validate' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.FullName -eq 'Microsoft.AnalysisServices.ValidationErrorCollection' } |
    Select-Object -First 1
if ($null -eq $method) { throw 'AMO validation method unavailable.' }
$invokeArgs = New-Object object[] 1
$invokeArgs[0] = $errors.PSObject.BaseObject
$valid = $method.Invoke($db.PSObject.BaseObject,$invokeArgs)
if (-not $valid) {
    foreach ($errorItem in $errors) { Write-Output ($errorItem | Format-List * | Out-String) }
    throw ('AMO model validation failed with ' + $errors.Count + ' error(s).')
}
[PSCustomObject]@{
    AMO = $assembly.FullName
    Dimensions = $db.Dimensions.Count
    NewHierarchies = 3
    OutcomeDetailKeyColumns = $db.Dimensions['Dim_Outcome'].Attributes['Outcome Detail'].KeyColumns.Count
    LegacyTimeHierarchyVisible = $cube.Dimensions['Dim_Time'].Hierarchies['Hierarchy'].Visible
    LocalValidationPassed = $valid
    ValidationErrors = $errors.Count
} | ConvertTo-Json
