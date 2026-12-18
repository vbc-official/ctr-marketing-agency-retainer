#!/usr/bin/env python3
"""Python runner and input validator for ctr-marketing-agency-retainer."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "112",
  "slug": "ctr-marketing-agency-retainer",
  "title": "Soạn thảo Hợp đồng dịch vụ Marketing/Quảng cáo gắn KPI và quyền tài khoản",
  "description": "Soạn thảo Hợp đồng dịch vụ Marketing tổng thể (Digital Marketing, Performance Ads, SEO, Social Media) theo gói định kỳ (Retainer), kiểm soát quyền sở hữu tài khoản quảng cáo, ngân sách truyền thông (Media Spend) và cơ chế KPI.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Khách hàng & Marketing Agency",
      "detail": "Thông tin pháp nhân, MST, người đại diện và đầu mối vận hành (Account Manager)."
    },
    {
      "field": "Phạm vi dịch vụ (SOW)",
      "detail": "Các kênh triển khai (FB, TikTok, Google, SEO), số lượng bài viết/video/thiết kế mỗi tháng."
    },
    {
      "field": "Cơ cấu chi phí",
      "detail": "Phí dịch vụ/quản lý cố định hàng tháng (Retainer Fee) và Ngân sách quảng cáo (Media Budget)."
    },
    {
      "field": "Chỉ số KPI cam kết",
      "detail": "KPI về sản lượng (Output) và KPI về hiệu quả (Reach, Click, Lead, CPL, ROAS - kèm điều kiện giả định)."
    },
    {
      "field": "Quyền tài khoản & Dữ liệu",
      "detail": "Bên nào đứng tên Tài khoản quảng cáo (BM/Ad Account), Fanpage, Landing page và dữ liệu Lead."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tách bạch Phí dịch vụ (Agency Fee) và Ngân sách quảng cáo (Media Spend)",
      "actions": [
        "Quy định rõ Khách hàng thanh toán trực tiếp tiền Media Spend cho nền tảng (Facebook/Google/TikTok) bằng thẻ của Khách hàng, hoặc chuyển hộ qua Agency có đối soát hóa đơn/sao kê thực chi.",
        "Xác định rõ phí quản lý của Agency tính cố định hay theo % trên tổng Media Spend."
      ]
    },
    {
      "stepTitle": "Khóa quyền sở hữu Tài khoản quảng cáo và Tài sản số",
      "actions": [
        "Bắt buộc Tài khoản quảng cáo (Business Manager/Ad Account), Pixel, Google Analytics và dữ liệu khách hàng (Leads) thuộc quyền sở hữu của Khách hàng; Agency chỉ được cấp quyền quản trị (Admin/Advertiser).",
        "Quy định bàn giao toàn bộ file thiết kế gốc (AI/PSD/Video không logo) và quyền quản trị khi kết thúc hợp đồng."
      ]
    },
    {
      "stepTitle": "Thiết lập Hệ thống KPI thực tế và Cơ chế thưởng/giảm trừ",
      "actions": [
        "Phân biệt Output KPI (đảm bảo 100% số lượng bài, thiết kế, báo cáo) và Performance KPI (CPL, ROAS, lượng đơn hàng).",
        "Gắn Performance KPI với các điều kiện tiên quyết từ phía Khách hàng (tốc độ tư vấn chốt đơn của đội Sale, chất lượng sản phẩm, ngân sách ads thực tế, không thay đổi giá bán đột ngột)."
      ]
    },
    {
      "stepTitle": "Quy định Quy trình duyệt nội dung và Trách nhiệm bản quyền",
      "actions": [
        "Thiết lập lịch duyệt kế hoạch nội dung (Content Calendar) hàng tuần/tháng; quy định thời hạn Khách hàng phản hồi (24-48 giờ).",
        "Agency cam kết sử dụng hình ảnh, font chữ, âm nhạc có bản quyền hợp pháp; Khách hàng chịu trách nhiệm về tính hợp pháp của sản phẩm và giấy phép quảng cáo."
      ]
    },
    {
      "stepTitle": "Thiết kế Nghiệm thu định kỳ hàng tháng và Chấm dứt hợp đồng",
      "actions": [
        "Quy định ngày chốt báo cáo tháng (ví dụ: ngày 05 tháng kế tiếp), lập Biên bản nghiệm thu tháng để xuất hóa đơn GTGT.",
        "Cho phép chấm dứt trước hạn nếu báo trước 30 ngày hoặc nếu Agency không đạt mức KPI tối thiểu (ví dụ < 60% KPI) trong 02 tháng liên tiếp."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc xuất hóa đơn Media Spend: Nếu Agency thu hộ chi hộ tiền quảng cáo nước ngoài (Meta/Google) mà đứng tên tài khoản Agency, cần lưu ý nghĩa vụ thuế nhà thầu (FCT) và hóa đơn đầu ra hợp lệ để Khách hàng được khấu trừ chi phí.",
    "Công thức đánh giá KPI tháng: Hoàn thành KPI = (Tỷ lệ đạt Output x Trọng số) + (Tỷ lệ đạt Performance x Trọng số).",
    "Mọi dữ liệu Lead thu thập được là tài sản mật của Khách hàng; Agency không được bán hoặc sử dụng cho đối thủ cạnh tranh."
  ],
  "pitfalls": [
    "Để Agency tự lập Tài khoản quảng cáo và giữ quyền Admin duy nhất, khi chia tay Khách hàng mất toàn bộ dữ liệu Pixel và lịch sử chiến dịch.",
    "Cam kết KPI doanh số/đơn hàng 100% lên vai Agency trong khi đội ngũ Sale, kho vận và giá bán thuộc quyền kiểm soát của Khách hàng.",
    "Gộp chung tiền Media Spend vào Phí dịch vụ mà không xử lý thuế nhà thầu hoặc hóa đơn hợp lệ, gây rủi ro thuế cho cả hai bên."
  ],
  "checklist": [
    "Hợp đồng dịch vụ Marketing/Quảng cáo đầy đủ điều khoản Retainer và KPI.",
    "Bảng phân tách Output KPI, Performance KPI và điều kiện miễn trừ trách nhiệm.",
    "Điều khoản bảo vệ quyền sở hữu Tài khoản Ads, Pixel, dữ liệu Lead và file thiết kế gốc.",
    "Mẫu Biên bản nghiệm thu tháng làm căn cứ xuất hóa đơn NĐ 70/2025/NĐ-CP."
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
