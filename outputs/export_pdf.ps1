$d = Split-Path -Parent $MyInvocation.MyCommand.Path
$pp = New-Object -ComObject PowerPoint.Application
$p = $pp.Presentations.Open("$d\PunyamSwarupPadhi_QuickKart.pptx", $true, $false, $false)
$p.SaveAs("$d\PunyamSwarupPadhi_QuickKart.pdf", 32); $p.Close(); $pp.Quit()
