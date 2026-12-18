<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-marketing-agency-retainer.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-marketing-agency-retainer'
)

$ErrorActionPreference = 'Stop'
$SkillId = '112'
$SkillSlug = 'ctr-marketing-agency-retainer'
$RepoUrl = 'https://github.com/vbc-official/ctr-marketing-agency-retainer.git'

$RequiredInputs = @(
    @{ Field = 'Khách hàng & Marketing Agency'; Detail = 'Thông tin pháp nhân, MST, người đại diện và đầu mối vận hành (Account Manager).' },
    @{ Field = 'Phạm vi dịch vụ (SOW)'; Detail = 'Các kênh triển khai (FB, TikTok, Google, SEO), số lượng bài viết/video/thiết kế mỗi tháng.' },
    @{ Field = 'Cơ cấu chi phí'; Detail = 'Phí dịch vụ/quản lý cố định hàng tháng (Retainer Fee) và Ngân sách quảng cáo (Media Budget).' },
    @{ Field = 'Chỉ số KPI cam kết'; Detail = 'KPI về sản lượng (Output) và KPI về hiệu quả (Reach, Click, Lead, CPL, ROAS - kèm điều kiện giả định).' },
    @{ Field = 'Quyền tài khoản & Dữ liệu'; Detail = 'Bên nào đứng tên Tài khoản quảng cáo (BM/Ad Account), Fanpage, Landing page và dữ liệu Lead.' }
)
$Checklist = @(
    'Hợp đồng dịch vụ Marketing/Quảng cáo đầy đủ điều khoản Retainer và KPI.',
    'Bảng phân tách Output KPI, Performance KPI và điều kiện miễn trừ trách nhiệm.',
    'Điều khoản bảo vệ quyền sở hữu Tài khoản Ads, Pixel, dữ liệu Lead và file thiết kế gốc.',
    'Mẫu Biên bản nghiệm thu tháng làm căn cứ xuất hóa đơn NĐ 70/2025/NĐ-CP.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng dịch vụ Marketing/Quảng cáo gắn KPI và quyền tài khoản'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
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
