<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-design-tokens-3tier-system.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-design-tokens-3tier-system'
)

$ErrorActionPreference = 'Stop'
$SkillId = '276'
$SkillSlug = 'uxd-design-tokens-3tier-system'
$RepoUrl = 'https://github.com/vbc-official/uxd-design-tokens-3tier-system.git'

$RequiredInputs = @(
    @{ Field = 'Brand & Theme Matrix'; Detail = 'List of supported brands, color modes (light, dark, high-contrast), and density modes.' },
    @{ Field = 'Target Platforms'; Detail = 'Output targets such as CSS custom properties, Tailwind config, iOS Swift, Android XML, or React Native.' },
    @{ Field = 'Visual Foundations'; Detail = 'Base color ramps, typographic scales, spacing units, border radii, and elevation shadow definitions.' },
    @{ Field = 'Figma / Code Tooling'; Detail = 'Token source of truth (Figma Variables, Tokens Studio, or Git JSON) and build tool (Style Dictionary v4+).' }
)
$Checklist = @(
    'W3C DTCG-compliant JSON token files organized into primitive, semantic, and component layers.',
    'Style Dictionary build configuration outputting CSS custom properties and typed JS/TS constants.',
    'Token naming specification and contribution guide for designers and frontend engineers.',
    'Automated CI check verifying zero broken aliases, zero primitive leaks, and full theme-mode parity.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Three-Tier Design Token Architecture (Primitive, Semantic, Component)'
            Category = 'UI/UX & Design Systems'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
