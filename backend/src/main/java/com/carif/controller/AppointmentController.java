package com.carif.controller;

import com.carif.entity.*;
import com.carif.repository.*;
import com.carif.service.AppointmentEmailService;
import com.carif.service.SocTelemetryService;
import com.carif.util.PhoneUtils;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.*;
import java.util.concurrent.ThreadLocalRandom;
import java.util.regex.Pattern;

@RestController
@RequestMapping("/api/appointments")
public class AppointmentController {

    private static final Pattern EMAIL_PATTERN =
            Pattern.compile("^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$");

    private final CarModelRepository modelRepo;
    private final CarVariantRepository variantRepo;
    private final TestDriveRepository testDriveRepo;
    private final LeadOpportunityRepository leadRepo;
    private final QuotationRepository quotationRepo;
    private final UserRepository userRepo;
    private final AppointmentEmailService emailService;
    private final SocTelemetryService socService;

    public AppointmentController(CarModelRepository modelRepo,
                                 CarVariantRepository variantRepo,
                                 TestDriveRepository testDriveRepo,
                                 LeadOpportunityRepository leadRepo,
                                 QuotationRepository quotationRepo,
                                 UserRepository userRepo,
                                 AppointmentEmailService emailService,
                                 SocTelemetryService socService) {
        this.modelRepo = modelRepo;
        this.variantRepo = variantRepo;
        this.testDriveRepo = testDriveRepo;
        this.leadRepo = leadRepo;
        this.quotationRepo = quotationRepo;
        this.userRepo = userRepo;
        this.emailService = emailService;
        this.socService = socService;
    }

    @PostMapping
    public ResponseEntity<?> createDealerAppointment(@RequestBody(required = false) Map<String, String> body,
                                                     Authentication auth,
                                                     HttpServletRequest request) {
        if (body == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "Dữ liệu yêu cầu không hợp lệ."));
        }

        String customerName = firstNonBlank(body.get("customerName"), body.get("fullName"));
        String rawPhone = firstNonBlank(body.get("customerPhone"), body.get("phone"));
        String customerEmail = firstNonBlank(body.get("customerEmail"), body.get("email")).toLowerCase();
        String carNameReq = firstNonBlank(body.get("carName"), body.get("modelName"));
        String modelSlugReq = firstNonBlank(body.get("modelSlug"), body.get("carSlug"));
        String rawDate = firstNonBlank(body.get("appointmentDate"), body.get("preferredDate"));
        String rawShowroom = firstNonBlank(body.get("showroom"), body.get("dealerLocation"));
        String notes = firstNonBlank(body.get("notes"), "");
        String clientIp = socService.extractClientIp(request);
        String userAgent = request.getHeader("User-Agent");

        // Phát hiện XSS / SQL Injection nếu kẻ tấn công chèn payload vào Họ tên, Email hoặc Ghi chú
        SocTelemetryService.AttackDetection textAttack = socService.detectAuthAttack(customerEmail, notes);
        SocTelemetryService.AttackDetection nameAttack = socService.detectAuthAttack(null, customerName);
        SocTelemetryService.AttackDetection detected = textAttack != null ? textAttack : nameAttack;
        if (detected != null) {
            socService.logEvent(
                    null,
                    customerEmail.isBlank() ? customerName : customerEmail,
                    detected.eventType(),
                    detected.mitreTechnique(),
                    detected.threatScore(),
                    detected.severity(),
                    "DETECTED",
                    clientIp,
                    null,
                    null,
                    "/api/appointments",
                    userAgent,
                    Map.of("attackVector", detected.eventType(), "signature", detected.signature(), "customerName", customerName),
                    "Phát hiện payload " + detected.eventType() + " (" + detected.mitreTechnique() + ") tại form Báo giá & Đặt lịch hẹn."
            );
            return ResponseEntity.badRequest().body(Map.of(
                    "message", "Dữ liệu nhập chứa ký tự hoặc mã HTML không hợp lệ. Vui lòng kiểm tra lại Họ tên, Email và Ghi chú."
            ));
        }

        if (customerName.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("message", "Vui lòng nhập họ và tên khách hàng."));
        }

        String normalizedPhone;
        try {
            normalizedPhone = PhoneUtils.normalizeVietnamPhone(rawPhone);
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }

        if (customerEmail.isBlank() || !EMAIL_PATTERN.matcher(customerEmail).matches()) {
            return ResponseEntity.badRequest().body(Map.of("message", "Vui lòng nhập địa chỉ Email hợp lệ để nhận bảng báo giá."));
        }

        LocalDate appointmentDate;
        try {
            appointmentDate = rawDate.isBlank() ? LocalDate.now().plusDays(1) : LocalDate.parse(rawDate);
        } catch (Exception ex) {
            return ResponseEntity.badRequest().body(Map.of("message", "Ngày dự kiến xem xe không hợp lệ (YYYY-MM-DD)."));
        }

        CarModelEntity model = resolveCarModel(modelSlugReq, carNameReq);
        if (model == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "Không tìm thấy mẫu xe Porsche/BMW phù hợp trong hệ thống."));
        }

        List<CarVariantEntity> variants = variantRepo.findByCarModelIdOrderByIdAsc(model.getId());
        if (variants.isEmpty()) {
            variants = variantRepo.findAll();
        }
        CarVariantEntity defaultVariant = variants.stream()
                .filter(CarVariantEntity::isDefaultVariant)
                .findFirst()
                .orElse(variants.isEmpty() ? null : variants.get(0));

        UserEntity loggedUser = null;
        if (auth != null && auth.getPrincipal() instanceof UserEntity principalUser && principalUser.getId() != null) {
            loggedUser = userRepo.findById(principalUser.getId()).orElse(null);
            if (loggedUser != null) {
                String curPhone = loggedUser.getPhone();
                if (curPhone == null || curPhone.isBlank() || "0000000000".equals(curPhone.trim())) {
                    loggedUser.setPhone(SocTelemetryService.truncate(normalizedPhone, 20));
                    userRepo.save(loggedUser);
                }
            }
        }

        AppointmentEmailService.ShowroomInfo showroom = emailService.resolveShowroom(rawShowroom);
        BigDecimal basePrice = defaultVariant != null ? defaultVariant.getPriceVnd() : new BigDecimal("10990000000");
        AppointmentEmailService.RollingBreakdown rolling = emailService.calculateRollingBreakdown(basePrice, showroom);

        String bookingCode = generateUniqueBookingCode();
        String quoteCode = generateUniqueQuoteCode();
        String safeName = SocTelemetryService.truncate(customerName, 150);
        String safePhone = SocTelemetryService.truncate(normalizedPhone, 20);
        String safeEmail = SocTelemetryService.truncate(customerEmail, 150);
        String safeDriveLocation = SocTelemetryService.truncate(showroom.shortLocation(), 30);

        TestDriveEntity savedAppointment;
        LeadOpportunityEntity savedLead;
        QuotationEntity savedQuote = null;
        try {
            // 1. Lưu lịch hẹn xem xe vào test_drives (tương thích an toàn cả schema VARCHAR(30) lẫn VARCHAR(150))
            TestDriveEntity appointment = new TestDriveEntity();
            appointment.setBookingCode(bookingCode);
            if (loggedUser != null) appointment.setUserId(loggedUser.getId());
            appointment.setCarModel(model);
            appointment.setCustomerName(safeName);
            appointment.setCustomerPhone(safePhone);
            appointment.setCustomerEmail(safeEmail);
            appointment.setDriverLicenseNo("Hẹn xem xe & Báo giá");
            appointment.setPreferredDate(appointmentDate);
            appointment.setPreferredTime("10:00");
            appointment.setDriveLocation(safeDriveLocation);
            appointment.setStatus("PENDING");
            appointment.setNotes(notes.isBlank()
                    ? "[Báo giá " + quoteCode + "] Hẹn xem xe tại " + showroom.displayAddress()
                    : "[Báo giá " + quoteCode + "] " + notes);
            savedAppointment = testDriveRepo.save(appointment);

            // 2. Tạo cơ hội CRM trong leads_opportunities cho bộ phận Sales xử lý trên Kanban
            LeadOpportunityEntity lead = new LeadOpportunityEntity();
            if (loggedUser != null) lead.setUserId(loggedUser.getId());
            lead.setCarModel(model);
            lead.setCustomerName(safeName);
            lead.setCustomerPhone(safePhone);
            lead.setCustomerEmail(safeEmail);
            lead.setExpectedBudgetVnd(basePrice);
            lead.setStage("NEW");
            lead.setSource("DEALER_APPOINTMENT");
            lead.setNotes("Mã hẹn: " + bookingCode + " | " + showroom.displayAddress() + " | Ngày xem: " + appointmentDate
                    + (notes.isBlank() ? "" : " | " + notes));
            savedLead = leadRepo.save(lead);

            // 3. Lưu bảng báo giá lăn bánh vào quotations
            if (defaultVariant != null) {
                QuotationEntity q = new QuotationEntity();
                q.setQuoteCode(quoteCode);
                if (loggedUser != null) q.setUserId(loggedUser.getId());
                q.setCarVariant(defaultVariant);
                q.setCustomerName(safeName);
                q.setCustomerPhone(safePhone);
                q.setProvinceCode(SocTelemetryService.truncate(showroom.provinceCode(), 20));
                q.setBasePriceVnd(rolling.basePriceVnd());
                q.setRegistrationTaxVnd(rolling.registrationTaxVnd());
                q.setPlateFeeVnd(rolling.plateFeeVnd());
                q.setAddonsTotalVnd(rolling.otherFeesVnd());
                q.setDiscountVnd(BigDecimal.ZERO);
                q.setGrandTotalVnd(rolling.grandTotalVnd());
                q.setStatus("SENT");
                q.setValidUntil(LocalDate.now().plusDays(15));
                savedQuote = quotationRepo.save(q);
            }
        } catch (Exception ex) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(Map.of(
                    "message", "Không thể lưu yêu cầu báo giá & đặt lịch hẹn xuống MySQL: " + ex.getMessage()
            ));
        }

        // 4. Gửi Email HTML xác nhận lịch hẹn + bảng tạm tính lăn bánh
        AppointmentEmailService.EmailDispatchResult emailResult = emailService.sendDealerQuoteConfirmationEmail(
                customerEmail,
                customerName,
                normalizedPhone,
                model.getName(),
                defaultVariant != null ? defaultVariant.getVariantName() : "Tiêu chuẩn",
                bookingCode,
                quoteCode,
                appointmentDate,
                showroom,
                rolling
        );

        socService.logEvent(
                loggedUser != null ? loggedUser.getId() : null,
                customerEmail,
                "DEALER_APPOINTMENT_CREATED",
                "T1078",
                5,
                "INFO",
                "RESOLVED",
                socService.extractClientIp(request),
                null,
                null,
                "/api/appointments",
                request.getHeader("User-Agent"),
                Map.of("bookingCode", bookingCode, "quoteCode", quoteCode, "model", model.getSlug(), "showroom", showroom.provinceCode()),
                "Khách hàng đặt lịch hẹn xem xe & nhận báo giá tại đại lý."
        );

        Map<String, Object> summary = new LinkedHashMap<>();
        summary.put("basePriceVnd", rolling.basePriceVnd());
        summary.put("taxPercent", rolling.taxPercent());
        summary.put("registrationTaxVnd", rolling.registrationTaxVnd());
        summary.put("plateFeeVnd", rolling.plateFeeVnd());
        summary.put("roadAndInsuranceVnd", rolling.otherFeesVnd());
        summary.put("grandTotalVnd", rolling.grandTotalVnd());

        Map<String, Object> resp = new LinkedHashMap<>();
        resp.put("success", true);
        resp.put("bookingCode", bookingCode);
        resp.put("quoteCode", quoteCode);
        resp.put("appointmentId", savedAppointment.getId());
        resp.put("leadId", savedLead.getId());
        resp.put("quotationId", savedQuote != null ? savedQuote.getId() : null);
        resp.put("carName", model.getName());
        resp.put("modelSlug", model.getSlug());
        resp.put("customerName", customerName);
        resp.put("customerPhone", normalizedPhone);
        resp.put("customerEmail", customerEmail);
        resp.put("appointmentDate", appointmentDate.toString());
        resp.put("showroom", showroom.displayAddress());
        resp.put("rollingSummary", summary);
        resp.put("emailSent", emailResult.sent());
        resp.put("emailMessage", emailResult.message());
        resp.put("message", "Đã đặt lịch hẹn xem xe (" + bookingCode + ") & lưu báo giá lăn bánh vào hệ thống!");

        return ResponseEntity.status(HttpStatus.CREATED).body(resp);
    }

    private CarModelEntity resolveCarModel(String slugReq, String nameReq) {
        if (!slugReq.isBlank()) {
            Optional<CarModelEntity> bySlug = modelRepo.findBySlug(slugReq.trim().toLowerCase());
            if (bySlug.isPresent()) return bySlug.get();
        }

        List<CarModelEntity> active = modelRepo.findByActiveTrueOrderByIdAsc();
        String combined = (slugReq + " " + nameReq).toLowerCase();

        // Exact token matching across all 13 Porsche & BMW models
        String inferredSlug = null;
        if (combined.contains("dakar")) inferredSlug = "porsche-911-dakar";
        else if (combined.contains("gt3")) inferredSlug = "porsche-911-gt3";
        else if (combined.contains("taycan")) inferredSlug = "porsche-taycan-turbo-s";
        else if (combined.contains("718") || combined.contains("cayman") || combined.contains("boxster")) inferredSlug = "porsche-718-cayman-gt4";
        else if (combined.contains("panamera")) inferredSlug = "porsche-panamera-gts";
        else if (combined.contains("macan")) inferredSlug = "porsche-macan-gts";
        else if (combined.contains("cayenne")) inferredSlug = "porsche-cayenne-turbo-gt";
        else if (combined.contains("xm")) inferredSlug = "bmw-xm-2026";
        else if (combined.contains("m4")) inferredSlug = "bmw-m4-competition";
        else if (combined.contains("330i") || combined.contains("3 series")) inferredSlug = "bmw-330i-m-sport";
        else if (combined.contains("x7")) inferredSlug = "bmw-x7-m60i";
        else if (combined.contains("m5")) inferredSlug = "bmw-m5-competition";
        else if (combined.contains("m2")) inferredSlug = "bmw-m2-coupe";

        if (inferredSlug != null) {
            String coreToken = inferredSlug.replace("-competition", "").replace("-coupe", "")
                    .replace("-turbo-gt", "").replace("-gts", "").replace("-2026", "").replace("-m-sport", "");
            for (CarModelEntity m : active) {
                String dbSlug = m.getSlug() != null ? m.getSlug().toLowerCase() : "";
                if (dbSlug.equalsIgnoreCase(inferredSlug) || dbSlug.contains(coreToken)) {
                    return m;
                }
            }
        }

        for (CarModelEntity m : active) {
            String mName = m.getName() != null ? m.getName().toLowerCase() : "";
            if (!nameReq.isBlank() && (mName.contains(nameReq.toLowerCase()) || nameReq.toLowerCase().contains(mName))) {
                return m;
            }
        }
        return active.isEmpty() ? null : active.get(0);
    }

    private String generateUniqueBookingCode() {
        for (int i = 0; i < 8; i++) {
            String candidate = "LH-" + ThreadLocalRandom.current().nextInt(100000, 1000000);
            if (!testDriveRepo.existsByBookingCode(candidate)) {
                return candidate;
            }
        }
        return "LH-" + (System.currentTimeMillis() % 100000000L);
    }

    private String generateUniqueQuoteCode() {
        int year = LocalDate.now().getYear();
        for (int i = 0; i < 8; i++) {
            String candidate = "BG-" + year + "-" + ThreadLocalRandom.current().nextInt(100000, 1000000);
            if (!quotationRepo.existsByQuoteCode(candidate)) {
                return candidate;
            }
        }
        return "BG-" + year + "-" + (System.currentTimeMillis() % 100000000L);
    }

    private static String firstNonBlank(String a, String b) {
        if (a != null && !a.isBlank()) return a.trim();
        if (b != null && !b.isBlank()) return b.trim();
        return "";
    }
}
