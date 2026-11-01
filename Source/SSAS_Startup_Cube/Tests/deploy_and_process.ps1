param(
    [string]$ServerName = 'localhost',
    [string]$ModelPath = ''
)

$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($ModelPath)) {
    $ModelPath = Join-Path (Split-Path $PSScriptRoot -Parent) 'StartupSurvival_SSAS\StartupSurvival_SSAS'
}

Write-Output "Loading Microsoft.AnalysisServices AMO assembly..."
$assembly = [Reflection.Assembly]::LoadWithPartialName('Microsoft.AnalysisServices')
if ($null -eq $assembly) {
    throw 'Microsoft.AnalysisServices AMO is required.'
}

function Read-AmoObject([string]$Name, [string]$TypeName) {
    if ($Name.EndsWith('.partitions')) {
        [xml]$partitionXml = Get-Content -LiteralPath (Join-Path $ModelPath $Name) -Raw
        $ns = New-Object Xml.XmlNamespaceManager($partitionXml.NameTable)
        $ns.AddNamespace('s', 'http://schemas.microsoft.com/analysisservices/2003/engine')
        foreach ($node in $partitionXml.SelectNodes('/s:Cube | /s:Cube/s:MeasureGroups/s:MeasureGroup', $ns)) {
            if ($null -eq $node.SelectSingleNode('s:Name', $ns)) {
                $idNode = $node.SelectSingleNode('s:ID', $ns)
                $nameNode = $partitionXml.CreateElement('Name', $ns.LookupNamespace('s'))
                $nameNode.InnerText = $idNode.InnerText
                $node.InsertAfter($nameNode, $idNode) | Out-Null
            }
        }
        $reader = [Xml.XmlReader]::Create((New-Object IO.StringReader($partitionXml.OuterXml)))
    } else {
        $reader = [Xml.XmlReader]::Create((Join-Path $ModelPath $Name))
    }
    try {
        $obj = New-Object $TypeName
        return [Microsoft.AnalysisServices.Utils]::Deserialize($reader, $obj)
    } catch {
        throw ($Name + ': ' + $_.Exception.Message)
    } finally {
        $reader.Close()
    }
}

Write-Output "Connecting to SSAS Server: $ServerName..."
$srv = New-Object Microsoft.AnalysisServices.Server
$srv.Connect($ServerName)
Write-Output "Connected successfully to SSAS Server version: $($srv.Version)"

Write-Output "Deserializing project metadata from: $ModelPath..."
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
    foreach ($part in $group.Partitions) {
        $cube.MeasureGroups[$group.ID].Partitions.Add($part.Clone()) | Out-Null
    }
}
$db.Cubes.Add($cube) | Out-Null

$dbName = $db.Name
if ($srv.Databases.Contains($dbName)) {
    Write-Output "Existing database '$dbName' found on server. Dropping old version..."
    $srv.Databases[$dbName].Drop([Microsoft.AnalysisServices.DropOptions]::AlterOrDeleteDependents)
    Write-Output "Old database dropped."
}

Write-Output "Deploying new database '$dbName' to server..."
$srv.Databases.Add($db) | Out-Null
$db.Update([Microsoft.AnalysisServices.UpdateOptions]::ExpandFull)
Write-Output "Metadata deployed successfully!"

Write-Output "Starting Process Full on database '$dbName'..."
$db.Process([Microsoft.AnalysisServices.ProcessType]::ProcessFull)
Write-Output "Process Full completed successfully!"

Write-Output "Validating deployed objects on server..."
$srv.Disconnect()
$srv.Connect($ServerName)
$deployedDb = $srv.Databases[$dbName]
$deployedCube = $deployedDb.Cubes['Startup Cube']

[PSCustomObject]@{
    DatabaseName = $deployedDb.Name
    DatabaseState = $deployedDb.State.ToString()
    LastProcessed = $deployedDb.LastProcessed
    CubeName = $deployedCube.Name
    CubeState = $deployedCube.State.ToString()
    Dimensions = ($deployedCube.Dimensions | ForEach-Object { "$($_.Name) (Hierarchies: $(($_.Hierarchies | ForEach-Object { $_.Name }) -join ', '))" })
} | Format-List
