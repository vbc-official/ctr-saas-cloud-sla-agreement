#!/usr/bin/env python3
"""Python runner and input validator for ctr-saas-cloud-sla-agreement."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "106",
  "slug": "ctr-saas-cloud-sla-agreement",
  "title": "Soạn thảo Hợp đồng dịch vụ Cloud/SaaS kèm cam kết chất lượng SLA",
  "description": "Soạn thảo Hợp đồng cung cấp dịch vụ phần mềm trên nền tảng đám mây (SaaS/Cloud Subscription) kèm Thỏa thuận mức độ dịch vụ (SLA), bảo vệ dữ liệu khách hàng, cơ chế tính phí thuê bao và giới hạn trách nhiệm.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Nhà cung cấp SaaS & Khách hàng",
      "detail": "Thông tin pháp nhân, tên sản phẩm phần mềm, tên miền/hệ thống triển khai."
    },
    {
      "field": "Gói dịch vụ & Thông số tài nguyên",
      "detail": "Số lượng user/chi nhánh, dung lượng lưu trữ, băng thông, module tính năng."
    },
    {
      "field": "Giá cước & Chu kỳ thanh toán",
      "detail": "Phí khởi tạo (nếu có), phí thuê bao định kỳ, cơ chế tăng giá khi gia hạn."
    },
    {
      "field": "Cam kết SLA (Uptime & Support)",
      "detail": "Tỷ lệ Uptime cam kết (99.5% - 99.9%), lịch bảo trì định kỳ, mức bồi hoàn Service Credit."
    },
    {
      "field": "Chính sách dữ liệu & Chấm dứt",
      "detail": "Tần suất sao lưu (Backup), thời gian lưu giữ và xuất trả dữ liệu sau khi hủy gói."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định mô hình cấp phép (License) và Quyền truy cập",
      "actions": [
        "Làm rõ đây là cấp quyền sử dụng dịch vụ có thời hạn, không chuyển giao quyền sở hữu mã nguồn cho Khách hàng.",
        "Quy định giới hạn số lượng người dùng (seats), cấm hành vi dịch ngược (reverse engineering) hoặc cho thuê lại trái phép."
      ]
    },
    {
      "stepTitle": "Thiết lập Cam kết chất lượng dịch vụ (SLA) và Service Credit",
      "actions": [
        "Định nghĩa công thức tính Uptime hàng tháng, loại trừ thời gian bảo trì định kỳ có báo trước và sự cố bất khả kháng/lỗi mạng phía Khách hàng.",
        "Quy định bảng mức khấu trừ phí dịch vụ (Service Credit) khi không đạt Uptime cam kết (ví dụ: Uptime < 99.5% hoàn 10% phí tháng)."
      ]
    },
    {
      "stepTitle": "Quy định Quyền sở hữu dữ liệu và Bảo vệ dữ liệu cá nhân",
      "actions": [
        "Khẳng định 100% dữ liệu nhập vào hệ thống thuộc quyền sở hữu của Khách hàng; Nhà cung cấp chỉ là Bên Xử lý dữ liệu theo ủy quyền.",
        "Cam kết chuẩn mã hóa, tần suất sao lưu tự động (RPO/RTO) và quy trình thông báo khi có sự cố rò rỉ dữ liệu."
      ]
    },
    {
      "stepTitle": "Thiết kế điều khoản Thanh toán, Gia hạn và Thay đổi gói",
      "actions": [
        "Quy định thời hạn thanh toán trước mỗi kỳ, quyền tạm khóa tài khoản nếu quá hạn sau khi đã thông báo nhắc nợ.",
        "Quy định rõ cơ chế nâng/hạ gói giữa kỳ và thông báo trước 30 ngày nếu điều chỉnh đơn giá cho kỳ gia hạn tiếp theo."
      ]
    },
    {
      "stepTitle": "Xây dựng quy trình Chuyển giao dữ liệu khi chấm dứt (Offboarding)",
      "actions": [
        "Cam kết cho phép Khách hàng xuất toàn bộ dữ liệu (CSV/Excel/JSON/SQL) trong vòng 30 ngày kể từ ngày chấm dứt hợp đồng.",
        "Quy định xóa vĩnh viễn dữ liệu khỏi máy chủ chính và bản sao lưu sau thời hạn lưu giữ nêu trên."
      ]
    }
  ],
  "rules": [
    "Công thức Uptime (%) = [(Tổng số phút trong tháng - Số phút gián đoạn ngoài kế hoạch) / Tổng số phút trong tháng] x 100%.",
    "Giới hạn trách nhiệm bồi thường (Liability Cap): Thường giới hạn ở tổng phí dịch vụ Khách hàng đã thanh toán trong 06-12 tháng gần nhất.",
    "Service Credit chỉ dùng để cấn trừ vào hóa đơn kỳ tiếp theo, không quy đổi thành tiền mặt (trừ kỳ cuối cùng)."
  ],
  "pitfalls": [
    "Cam kết Uptime 99.99% nhưng không loại trừ thời gian bảo trì định kỳ hoặc lỗi từ bên thứ ba (nhà mạng, AWS/GCP), dễ dẫn đến tranh chấp bồi thường.",
    "Không quy định thời hạn xuất trả và xóa dữ liệu khi hết hợp đồng, khiến Khách hàng bị kẹt dữ liệu hoặc Nhà cung cấp gánh rủi ro lưu giữ dữ liệu trái phép.",
    "Quên phân định trách nhiệm bảo vệ dữ liệu cá nhân theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP."
  ],
  "checklist": [
    "Hợp đồng dịch vụ Cloud/SaaS chuẩn pháp lý và thực tiễn vận hành phần mềm.",
    "Phụ lục SLA quy định rõ công thức Uptime, thời gian hỗ trợ và bảng Service Credit.",
    "Điều khoản Bảo vệ dữ liệu cá nhân và quy trình Offboarding xuất trả dữ liệu.",
    "Điều khoản giới hạn trách nhiệm và quyền tạm ngưng dịch vụ khi quá hạn thanh toán."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
