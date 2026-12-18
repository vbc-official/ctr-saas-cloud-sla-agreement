#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="106"
SKILL_SLUG="ctr-saas-cloud-sla-agreement"
REPO_URL="https://github.com/vbc-official/ctr-saas-cloud-sla-agreement.git"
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
  printf '  - %s: %s\n' "Nhà cung cấp SaaS & Khách hàng" "Thông tin pháp nhân, tên sản phẩm phần mềm, tên miền/hệ thống triển khai."
  printf '  - %s: %s\n' "Gói dịch vụ & Thông số tài nguyên" "Số lượng user/chi nhánh, dung lượng lưu trữ, băng thông, module tính năng."
  printf '  - %s: %s\n' "Giá cước & Chu kỳ thanh toán" "Phí khởi tạo (nếu có), phí thuê bao định kỳ, cơ chế tăng giá khi gia hạn."
  printf '  - %s: %s\n' "Cam kết SLA (Uptime & Support)" "Tỷ lệ Uptime cam kết (99.5% - 99.9%), lịch bảo trì định kỳ, mức bồi hoàn Service Credit."
  printf '  - %s: %s\n' "Chính sách dữ liệu & Chấm dứt" "Tần suất sao lưu (Backup), thời gian lưu giữ và xuất trả dữ liệu sau khi hủy gói."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hợp đồng dịch vụ Cloud/SaaS chuẩn pháp lý và thực tiễn vận hành phần mềm."
  printf '%s\n' "2. [ ] Phụ lục SLA quy định rõ công thức Uptime, thời gian hỗ trợ và bảng Service Credit."
  printf '%s\n' "3. [ ] Điều khoản Bảo vệ dữ liệu cá nhân và quy trình Offboarding xuất trả dữ liệu."
  printf '%s\n' "4. [ ] Điều khoản giới hạn trách nhiệm và quyền tạm ngưng dịch vụ khi quá hạn thanh toán."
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
