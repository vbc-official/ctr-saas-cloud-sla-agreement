import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
