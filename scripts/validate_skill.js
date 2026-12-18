#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
