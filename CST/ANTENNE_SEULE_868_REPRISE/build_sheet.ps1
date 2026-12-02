param([string]$OutputDirectory=(Join-Path $PSScriptRoot 'modeles'))
$ErrorActionPreference='Stop'
New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
$dest=Join-Path ([IO.Path]::GetFullPath($OutputDirectory)) 'Antenne_feuille_reference.cst'
if(Test-Path -LiteralPath $dest){throw 'Project already exists; choose a different output directory'}
$app=New-Object -ComObject CSTStudio.Application
$m=$app.NewMWS()
$app.SetQuietMode($true)
try {
$code=@'
With Units
.Geometry "mm"
.Frequency "GHz"
.Time "ns"
End With
StoreParameter "feed_x", 52.95
StoreParameter "feed_length", 7
StoreParameter "tip_trim", 0
StoreParameter "eps_FR4", 4.3
StoreParameter "tanD_FR4", 0.02
Solver.FrequencyRange "0.7", "1"
With Material
.Reset
.Name "FR4_PROVISOIRE"
.Type "Normal"
.Epsilon "eps_FR4"
.Mue "1"
.TanD "tanD_FR4"
.TanDFreq "0.868"
.TanDGiven "True"
.Colour "0.2", "0.5", "0.2"
.Create
End With
With Material
.Reset
.Name "Cuivre"
.Type "Lossy metal"
.Kappa "5.8e7"
.Mue "1"
.Colour "1", "0.6", "0.2"
.Create
End With
With Brick
.Reset
.Name "Support_FR4"
.Component "Antenne"
.Material "FR4_PROVISOIRE"
.Xrange "50", "80"
.Yrange "-110", "-50"
.Zrange "-0.8", "0"
.Create
End With
With Brick
.Reset
.Name "Masse_reference"
.Component "Antenne"
.Material "Cuivre"
.Xrange "50", "80"
.Yrange "-110", "-60.5"
.Zrange "0", "0"
.Create
End With
'@
if(!$m.AddToHistory('Antenna only: materials, support and reference ground',$code)){throw 'CST rejected support'}
$rects=@(
 @('Court_circuit_IFA','50.499999','51.546391','-60.5','-50.5'),
 @('Alimentation','feed_x-0.5','feed_x+0.5','-51.4-feed_length','-51.4'),
 @('Branche_interieure','55.482817','56.579037','-58.05','-53.5'),
 @('Extremite_ouverte','55.482818','69.534364-tip_trim','-54.55','-53.5'),
 @('Brin_superieur','50.499999','79.499999','-51.5','-50.5'),
 @('Brin_inferieur','55.482817','79.499999','-58.05','-57'),
 @('Brin_droit','78.403779','79.499999','-58.05','-50.5')
)
foreach($r in $rects){
$brick=@"
With Brick
.Reset
.Name "$($r[0])"
.Component "Antenne"
.Material "Cuivre"
.Xrange "$($r[1])", "$($r[2])"
.Yrange "$($r[3])", "$($r[4])"
.Zrange "0", "0"
.Create
End With
"@
if(!$m.AddToHistory("Radiator: $($r[0])",$brick)){throw 'CST rejected radiator'}
}
$unions=''
foreach($r in $rects){$unions+="Solid.Add ""Antenne:Masse_reference"", ""Antenne:$($r[0])""`n"}
if(!$m.AddToHistory('Union of opaque copper sheets: thin conductor approximation',$unions)){throw 'CST rejected copper union'}
$settings=@'
With Background
.Type "Normal"
.Epsilon "1"
.Mu "1"
End With
With Boundary
.Xmin "expanded open"
.Xmax "expanded open"
.Ymin "expanded open"
.Ymax "expanded open"
.Zmin "expanded open"
.Zmax "expanded open"
End With
Pick.ClearAllPicks
Pick.AddEdge feed_x-0.5, -51.4-feed_length, 0, feed_x+0.5, -51.4-feed_length, 0
Pick.AddEdge feed_x-0.5, -60.5, 0, feed_x+0.5, -60.5, 0
With DiscreteFacePort
.Reset
.PortNumber "1"
.Type "SParameter"
.Impedance "50"
.SetP1 "True", "feed_x", "-51.4-feed_length", "0"
.SetP2 "True", "feed_x", "-60.5", "0"
.CenterEdge "True"
.LocalCoordinates "False"
.Create
End With
ChangeSolverType "HF Frequency Domain"
'@
if(!$m.AddToHistory('1mm face port at physical feed and ground edges',$settings)){throw 'CST rejected port'}
$m.SaveAs($dest,$true)
$m.SelectTreeItem('Components\Antenne') | Out-Null
($m.Plot()).ZoomToStructure()
$m.Save()
Write-Output $dest
}finally{$app.SetQuietMode($false)}
