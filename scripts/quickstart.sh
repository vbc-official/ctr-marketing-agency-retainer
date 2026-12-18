#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="112"
SKILL_SLUG="ctr-marketing-agency-retainer"
REPO_URL="https://github.com/vbc-official/ctr-marketing-agency-retainer.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Khách hàng & Marketing Agency" "Thông tin pháp nhân, MST, người đại diện và đầu mối vận hành (Account Manager)."
  printf '  - %s: %s\n' "Phạm vi dịch vụ (SOW)" "Các kênh triển khai (FB, TikTok, Google, SEO), số lượng bài viết/video/thiết kế mỗi tháng."
  printf '  - %s: %s\n' "Cơ cấu chi phí" "Phí dịch vụ/quản lý cố định hàng tháng (Retainer Fee) và Ngân sách quảng cáo (Media Budget)."
  printf '  - %s: %s\n' "Chỉ số KPI cam kết" "KPI về sản lượng (Output) và KPI về hiệu quả (Reach, Click, Lead, CPL, ROAS - kèm điều kiện giả định)."
  printf '  - %s: %s\n' "Quyền tài khoản & Dữ liệu" "Bên nào đứng tên Tài khoản quảng cáo (BM/Ad Account), Fanpage, Landing page và dữ liệu Lead."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hợp đồng dịch vụ Marketing/Quảng cáo đầy đủ điều khoản Retainer và KPI."
  printf '%s\n' "2. [ ] Bảng phân tách Output KPI, Performance KPI và điều kiện miễn trừ trách nhiệm."
  printf '%s\n' "3. [ ] Điều khoản bảo vệ quyền sở hữu Tài khoản Ads, Pixel, dữ liệu Lead và file thiết kế gốc."
  printf '%s\n' "4. [ ] Mẫu Biên bản nghiệm thu tháng làm căn cứ xuất hóa đơn NĐ 70/2025/NĐ-CP."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
