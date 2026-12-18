$ErrorActionPreference='Stop'
$folder=(Get-Location).Path
$power=New-Object -ComObject PowerPoint.Application
$deck=$power.Presentations.Open("$folder\北京公共充电研究_V8完整汇报.pptx",-1,0,0)
try { $deck.SaveAs("$folder\北京公共充电研究_V8预览.pdf",32) } finally { $deck.Close() }
