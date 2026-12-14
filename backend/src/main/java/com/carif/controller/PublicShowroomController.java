package com.carif.controller;

import com.carif.entity.*;
import com.carif.repository.*;
import com.carif.util.PhoneUtils;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.*;

@RestController
@RequestMapping("/api/public")
public class PublicShowroomController {

    private final BrandRepository brandRepo;
    private final CarModelRepository modelRepo;
    private final CarVariantRepository variantRepo;
    private final Car3dConfigRepository configRepo;
    private final TestDriveRepository testDriveRepo;
    private final LeadOpportunityRepository leadRepo;
    private final UserRepository userRepo;

    public PublicShowroomController(BrandRepository brandRepo,
                                    CarModelRepository modelRepo,
                                    CarVariantRepository variantRepo,
                                    Car3dConfigRepository configRepo,
                                    TestDriveRepository testDriveRepo,
                                    LeadOpportunityRepository leadRepo,
                                    UserRepository userRepo) {
        this.brandRepo = brandRepo;
        this.modelRepo = modelRepo;
        this.variantRepo = variantRepo;
        this.configRepo = configRepo;
        this.testDriveRepo = testDriveRepo;
        this.leadRepo = leadRepo;
        this.userRepo = userRepo;
    }

    @GetMapping("/health")
    public Map<String, Object> health() {
        return Map.of(
                "status", "UP",
                "database", "MySQL 8.0 CE (car_showroom)",
                "modelsCount", modelRepo.count(),
                "brandsCount", brandRepo.count()
        );
    }

    @GetMapping("/catalog")
    public Map<String, Object> catalog() {
        List<CarModelEntity> models = modelRepo.findByActiveTrueOrderByIdAsc();
        List<Map<String, Object>> items = new ArrayList<>();
        for (CarModelEntity m : models) {
            Map<String, Object> row = new LinkedHashMap<>();
            row.put("id", m.getId());
            row.put("slug", m.getSlug());
            row.put("name", m.getName());
            row.put("brand", m.getBrand().getName());
            row.put("segment", m.getSegment());
            row.put("modelYear", m.getModelYear());
            row.put("heroImageUrl", m.getHeroImageUrl());
            row.put("detailPage", m.getDetailPage());
            row.put("variants", variantRepo.findByCarModelIdOrderByIdAsc(m.getId()));
            row.put("configs3d", configRepo.findByCarModelIdOrderByIdAsc(m.getId()));
            items.add(row);
        }
        return Map.of("brands", brandRepo.findAll(), "models", items);
    }

    @PostMapping("/test-drives")
    public ResponseEntity<?> bookTestDrive(@RequestBody Map<String, String> body, Authentication auth) {
        String slug = body.getOrDefault("modelSlug", "porsche-911-gt3");
        CarModelEntity model = modelRepo.findBySlug(slug)
                .orElseGet(() -> modelRepo.findByActiveTrueOrderByIdAsc().stream().findFirst().orElse(null));
        if (model == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "Không tìm thấy mẫu xe phù hợp."));
        }

        String normalizedPhone;
        try {
            normalizedPhone = PhoneUtils.normalizeVietnamPhone(body.get("customerPhone"));
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }
        syncMissingUserPhone(auth, normalizedPhone);

        TestDriveEntity td = new TestDriveEntity();
        td.setBookingCode("TD-" + System.currentTimeMillis() % 1000000);
        td.setCarModel(model);
        td.setCustomerName(body.getOrDefault("customerName", "Khách hàng VIP"));
        td.setCustomerPhone(normalizedPhone);
        td.setCustomerEmail(body.get("customerEmail"));
        td.setDriverLicenseNo(body.getOrDefault("driverLicenseNo", "Chờ bổ sung GPLX"));
        td.setPreferredDate(body.containsKey("preferredDate") && !body.get("preferredDate").isBlank()
                ? LocalDate.parse(body.get("preferredDate"))
                : LocalDate.now().plusDays(1));
        td.setPreferredTime(body.getOrDefault("preferredTime", "09:30"));
        td.setDriveLocation(body.getOrDefault("driveLocation", "AT_SHOWROOM"));
        td.setStatus("PENDING");
        td.setNotes(body.get("notes"));
        TestDriveEntity saved = testDriveRepo.save(td);

        return ResponseEntity.status(HttpStatus.CREATED).body(saved);
    }

    @PostMapping("/leads")
    public ResponseEntity<?> createLead(@RequestBody Map<String, String> body, Authentication auth) {
        String slug = body.getOrDefault("modelSlug", "porsche-911-gt3");
        CarModelEntity model = modelRepo.findBySlug(slug)
                .orElseGet(() -> modelRepo.findByActiveTrueOrderByIdAsc().stream().findFirst().orElse(null));
        if (model == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "Không tìm thấy mẫu xe."));
        }

        String normalizedPhone;
        try {
            normalizedPhone = PhoneUtils.normalizeVietnamPhone(body.get("customerPhone"));
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }
        syncMissingUserPhone(auth, normalizedPhone);

        LeadOpportunityEntity lead = new LeadOpportunityEntity();
        lead.setCarModel(model);
        lead.setCustomerName(body.getOrDefault("customerName", "Khách hàng tư vấn"));
        lead.setCustomerPhone(normalizedPhone);
        lead.setCustomerEmail(body.get("customerEmail"));
        lead.setExpectedBudgetVnd(new BigDecimal(body.getOrDefault("budgetVnd", "10990000000")));
        lead.setStage("NEW");
        lead.setSource(body.getOrDefault("source", "WEBSITE"));
        lead.setNotes(body.get("notes"));
        return ResponseEntity.status(HttpStatus.CREATED).body(leadRepo.save(lead));
    }

    private void syncMissingUserPhone(Authentication auth, String normalizedPhone) {
        if (auth != null && auth.getPrincipal() instanceof UserEntity user) {
            String current = user.getPhone();
            if (current == null || current.isBlank() || "0000000000".equals(current.trim())) {
                user.setPhone(normalizedPhone);
                userRepo.save(user);
            }
        }
    }
}
