package com.carif.controller;

import com.carif.entity.*;
import com.carif.repository.*;
import com.carif.util.PhoneUtils;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.*;

@RestController
@RequestMapping("/api/admin")
public class AdminDashboardController {

    private final BrandRepository brandRepo;
    private final CarModelRepository modelRepo;
    private final CarVariantRepository variantRepo;
    private final Car3dConfigRepository configRepo;
    private final VehicleInventoryRepository inventoryRepo;
    private final LeadOpportunityRepository leadRepo;
    private final TestDriveRepository testDriveRepo;
    private final QuotationRepository quotationRepo;
    private final OrderRepository orderRepo;
    private final AfterSalesCareRepository afterSalesRepo;
    private final UserRepository userRepo;
    private final RoleRepository roleRepo;
    private final SecurityEventRepository eventRepo;
    private final IpBlacklistRepository blacklistRepo;

    public AdminDashboardController(BrandRepository brandRepo,
                                    CarModelRepository modelRepo,
                                    CarVariantRepository variantRepo,
                                    Car3dConfigRepository configRepo,
                                    VehicleInventoryRepository inventoryRepo,
                                    LeadOpportunityRepository leadRepo,
                                    TestDriveRepository testDriveRepo,
                                    QuotationRepository quotationRepo,
                                    OrderRepository orderRepo,
                                    AfterSalesCareRepository afterSalesRepo,
                                    UserRepository userRepo,
                                    RoleRepository roleRepo,
                                    SecurityEventRepository eventRepo,
                                    IpBlacklistRepository blacklistRepo) {
        this.brandRepo = brandRepo;
        this.modelRepo = modelRepo;
        this.variantRepo = variantRepo;
        this.configRepo = configRepo;
        this.inventoryRepo = inventoryRepo;
        this.leadRepo = leadRepo;
        this.testDriveRepo = testDriveRepo;
        this.quotationRepo = quotationRepo;
        this.orderRepo = orderRepo;
        this.afterSalesRepo = afterSalesRepo;
        this.userRepo = userRepo;
        this.roleRepo = roleRepo;
        this.eventRepo = eventRepo;
        this.blacklistRepo = blacklistRepo;
    }

    @GetMapping("/overview")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT','INVENTORY_MANAGER')")
    public Map<String, Object> overview(Authentication auth) {
        UserEntity admin = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        String roleCode = admin != null && admin.getRole() != null ? admin.getRole().getCode() : "SUPER_ADMIN";
        List<OrderEntity> allOrders = orderRepo.findAllByOrderByIdDesc();
        List<VehicleInventoryEntity> allInv = inventoryRepo.findAllByOrderByIdDesc();

        BigDecimal totalRevenue = allOrders.stream()
                .map(OrderEntity::getPaidAmountVnd)
                .filter(Objects::nonNull)
                .reduce(BigDecimal.ZERO, BigDecimal::add);

        BigDecimal inventoryValue = allInv.stream()
                .filter(v -> !"DELIVERED".equals(v.getStatus()))
                .map(v -> v.getCarVariant().getPriceVnd())
                .reduce(BigDecimal.ZERO, BigDecimal::add);

        Map<String, Object> res = new LinkedHashMap<>();
        res.put("adminName", admin != null ? admin.getFullName() : "Super Admin");
        res.put("adminRole", roleCode);
        res.put("totalModels", modelRepo.count());
        res.put("totalInventory", allInv.size());
        res.put("availableUnits", inventoryRepo.countByStatus("AVAILABLE"));
        res.put("totalOrders", allOrders.size());
        res.put("totalLeads", leadRepo.count());
        res.put("pendingTestDrives", testDriveRepo.findAllByOrderByIdDesc().stream().filter(t -> "PENDING".equals(t.getStatus())).count());
        res.put("totalRevenueVnd", totalRevenue);
        res.put("inventoryValueVnd", inventoryValue);
        res.put("lockedAccounts", userRepo.countByLockedTrue());
        res.put("activeBlacklistedIps", blacklistRepo.findByActiveTrueOrderByBlockedAtDesc().size());
        res.put("openSecurityEvents", eventRepo.countByStatusIn(List.of("DETECTED", "INVESTIGATING")));
        return res;
    }

    @GetMapping("/brands")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT','INVENTORY_MANAGER')")
    public List<BrandEntity> listBrands() {
        return brandRepo.findAll();
    }

    @PostMapping("/brands")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','INVENTORY_MANAGER')")
    public ResponseEntity<BrandEntity> createBrand(@RequestBody BrandEntity brand) {
        return ResponseEntity.status(HttpStatus.CREATED).body(brandRepo.save(brand));
    }

    @GetMapping("/models")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT','INVENTORY_MANAGER')")
    public Map<String, Object> listModelsAndVariants() {
        return Map.of(
                "models", modelRepo.findByActiveTrueOrderByIdAsc(),
                "variants", variantRepo.findAll(),
                "configs3d", configRepo.findAll()
        );
    }

    @GetMapping("/inventory")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','INVENTORY_MANAGER')")
    public List<VehicleInventoryEntity> listInventory() {
        return inventoryRepo.findAllByOrderByIdDesc();
    }

    @PostMapping("/inventory")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','INVENTORY_MANAGER')")
    public ResponseEntity<?> addInventory(@RequestBody Map<String, Object> body) {
        Long variantId = Long.valueOf(String.valueOf(body.get("carVariantId")));
        CarVariantEntity variant = variantRepo.findById(variantId).orElse(null);
        if (variant == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "Không tìm thấy phiên bản xe."));
        }
        VehicleInventoryEntity inv = new VehicleInventoryEntity();
        inv.setCarVariant(variant);
        inv.setVinNumber(String.valueOf(body.get("vinNumber")).toUpperCase());
        String branchCode = String.valueOf(body.getOrDefault("branchCode", "TPHCM"));
        inv.setBranchCode(branchCode);
        inv.setBranchName("HANOI".equals(branchCode) ? "Showroom Hà Nội (Long Biên)"
                : ("DANANG".equals(branchCode) ? "Showroom Đà Nẵng (Hải Châu)" : "Showroom TP.HCM (Phú Mỹ Hưng)"));
        inv.setWarehouseZone(String.valueOf(body.getOrDefault("warehouseZone", "Khu A - Ô 01")));
        inv.setExteriorColor(String.valueOf(body.getOrDefault("exteriorColor", "Guards Red")));
        inv.setInteriorColor(String.valueOf(body.getOrDefault("interiorColor", "Race-Tex Black")));
        inv.setMileageKm(Integer.parseInt(String.valueOf(body.getOrDefault("mileageKm", 0))));
        inv.setStatus(String.valueOf(body.getOrDefault("status", "AVAILABLE")));
        return ResponseEntity.status(HttpStatus.CREATED).body(inventoryRepo.save(inv));
    }

    @PatchMapping("/inventory/{vin}/status")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','INVENTORY_MANAGER')")
    public ResponseEntity<?> updateInventoryStatus(@PathVariable String vin, @RequestBody Map<String, String> body) {
        VehicleInventoryEntity inv = inventoryRepo.findByVinNumber(vin).orElse(null);
        if (inv == null) {
            return ResponseEntity.notFound().build();
        }
        String newStatus = body.getOrDefault("status", inv.getStatus());
        inv.setStatus(newStatus);
        if ("LOCKED".equals(newStatus)) {
            inv.setHoldUntil(LocalDateTime.now().plusMinutes(15));
        } else {
            inv.setHoldUntil(null);
        }
        return ResponseEntity.ok(inventoryRepo.save(inv));
    }

    @DeleteMapping("/inventory/{vin}")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','INVENTORY_MANAGER')")
    public ResponseEntity<?> deleteInventory(@PathVariable String vin) {
        VehicleInventoryEntity inv = inventoryRepo.findByVinNumber(vin).orElse(null);
        if (inv == null) {
            return ResponseEntity.notFound().build();
        }
        try {
            inventoryRepo.delete(inv);
        } catch (org.springframework.dao.DataIntegrityViolationException e) {
            return ResponseEntity.status(HttpStatus.CONFLICT)
                    .body(Map.of("message", "Xe đã gắn với đơn hàng, không thể xóa."));
        }
        return ResponseEntity.ok(Map.of("vinNumber", vin));
    }

    @GetMapping("/orders")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public List<OrderEntity> listOrders() {
        return orderRepo.findAllByOrderByIdDesc();
    }

    @PostMapping("/orders")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public ResponseEntity<?> createOrder(@RequestBody Map<String, Object> body, Authentication auth) {
        UserEntity admin = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        String vin = String.valueOf(body.getOrDefault("vinNumber", ""));
        VehicleInventoryEntity inv = !vin.isBlank()
                ? inventoryRepo.findByVinNumber(vin).orElse(null)
                : null;
        if (inv == null && body.get("carVariantId") != null) {
            Long reqVariantId = Long.valueOf(String.valueOf(body.get("carVariantId")));
            inv = inventoryRepo.findAllByOrderByIdDesc().stream()
                    .filter(u -> u.getCarVariant() != null && reqVariantId.equals(u.getCarVariant().getId())
                            && ("AVAILABLE".equals(u.getStatus()) || "LOCKED".equals(u.getStatus())))
                    .findFirst()
                    .orElse(null);
        }
        if (inv == null) {
            inv = inventoryRepo.findAllByOrderByIdDesc().stream()
                    .filter(u -> "AVAILABLE".equals(u.getStatus()))
                    .findFirst()
                    .orElseGet(() -> inventoryRepo.findAllByOrderByIdDesc().stream().findFirst().orElse(null));
        }
        if (inv == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "Không tìm thấy xe trong kho."));
        }

        String normalizedPhone;
        try {
            normalizedPhone = PhoneUtils.normalizeVietnamPhone(body.get("customerPhone") != null ? String.valueOf(body.get("customerPhone")) : null);
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }

        OrderEntity order = new OrderEntity();
        order.setOrderCode("DH-2026-" + (1000 + (System.currentTimeMillis() % 9000)));
        order.setVehicleInventory(inv);
        if (admin != null) order.setProcessedBy(admin.getId());
        order.setCustomerName(String.valueOf(body.get("customerName")));
        order.setCustomerPhone(normalizedPhone);
        order.setCustomerEmail(String.valueOf(body.getOrDefault("customerEmail", "vip@carif.vn")));
        order.setCustomerIdCard(String.valueOf(body.getOrDefault("customerIdCard", "")));
        order.setCustomerAddress(String.valueOf(body.getOrDefault("customerAddress", "")));
        order.setPaymentType(String.valueOf(body.getOrDefault("paymentType", "DEPOSIT")));
        order.setTotalPriceVnd(inv.getCarVariant().getPriceVnd());
        BigDecimal dep = new BigDecimal(String.valueOf(body.getOrDefault("depositAmountVnd", "500000000")));
        order.setDepositAmountVnd(dep);
        order.setPaidAmountVnd(dep);
        order.setPaymentMethod(String.valueOf(body.getOrDefault("paymentMethod", "BANK_TRANSFER")));
        order.setPaymentStatus("PARTIAL_PAID");
        order.setDeliveryStatus("PREPARING");
        order.setTransactionRef(String.valueOf(body.getOrDefault("transactionRef", "CARIF-TXN")));
        order.setNotes(String.valueOf(body.getOrDefault("notes", "")));

        inv.setStatus("RESERVED");
        inv.setHoldUntil(null);
        inventoryRepo.save(inv);

        return ResponseEntity.status(HttpStatus.CREATED).body(orderRepo.save(order));
    }

    @GetMapping("/leads")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public List<LeadOpportunityEntity> listLeads() {
        return leadRepo.findAllByOrderByIdDesc();
    }

    @PatchMapping("/leads/{id}/stage")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public ResponseEntity<?> updateLeadStage(@PathVariable Long id, @RequestBody Map<String, String> body) {
        LeadOpportunityEntity lead = leadRepo.findById(id).orElse(null);
        if (lead == null) return ResponseEntity.notFound().build();
        lead.setStage(body.getOrDefault("stage", lead.getStage()));
        return ResponseEntity.ok(leadRepo.save(lead));
    }

    @GetMapping("/test-drives")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public List<TestDriveEntity> listTestDrives() {
        return testDriveRepo.findAllByOrderByIdDesc();
    }

    @PatchMapping("/test-drives/{id}/status")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public ResponseEntity<?> updateTestDriveStatus(@PathVariable Long id, @RequestBody Map<String, String> body) {
        TestDriveEntity td = testDriveRepo.findById(id).orElse(null);
        if (td == null) return ResponseEntity.notFound().build();
        td.setStatus(body.getOrDefault("status", td.getStatus()));
        return ResponseEntity.ok(testDriveRepo.save(td));
    }

    @GetMapping("/quotations")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public List<QuotationEntity> listQuotations() {
        return quotationRepo.findAllByOrderByIdDesc();
    }

    @PostMapping("/quotations")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public ResponseEntity<?> createQuotation(@RequestBody Map<String, Object> body, Authentication auth) {
        UserEntity admin = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        Long variantId = Long.valueOf(String.valueOf(body.getOrDefault("carVariantId", 1)));
        CarVariantEntity variant = variantRepo.findById(variantId).orElse(null);
        if (variant == null) return ResponseEntity.badRequest().body(Map.of("message", "Không tìm thấy phiên bản xe."));

        String rawQuotePhone = body.get("customerPhone") != null ? String.valueOf(body.get("customerPhone")) : "";
        String normalizedQuotePhone;
        try {
            normalizedQuotePhone = PhoneUtils.normalizeOptionalVietnamPhone(rawQuotePhone);
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }

        QuotationEntity q = new QuotationEntity();
        q.setQuoteCode("BG-2026-" + (1000 + (System.currentTimeMillis() % 9000)));
        q.setCarVariant(variant);
        if (admin != null) q.setCreatedBy(admin.getId());
        q.setCustomerName(String.valueOf(body.getOrDefault("customerName", "Khách hàng VIP")));
        q.setCustomerPhone(normalizedQuotePhone != null ? normalizedQuotePhone : "");
        q.setProvinceCode(String.valueOf(body.getOrDefault("provinceCode", "TPHCM")));
        q.setBasePriceVnd(variant.getPriceVnd());
        q.setRegistrationTaxVnd(new BigDecimal(String.valueOf(body.getOrDefault("registrationTaxVnd", "0"))));
        q.setPlateFeeVnd(new BigDecimal(String.valueOf(body.getOrDefault("plateFeeVnd", "20000000"))));
        q.setAddonsTotalVnd(new BigDecimal(String.valueOf(body.getOrDefault("addonsTotalVnd", "0"))));
        q.setDiscountVnd(new BigDecimal(String.valueOf(body.getOrDefault("discountVnd", "0"))));
        q.setGrandTotalVnd(new BigDecimal(String.valueOf(body.getOrDefault("grandTotalVnd", variant.getPriceVnd().toPlainString()))));
        q.setValidUntil(LocalDate.now().plusDays(15));
        return ResponseEntity.status(HttpStatus.CREATED).body(quotationRepo.save(q));
    }

    @GetMapping("/customers")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public List<UserEntity> listCustomers() {
        return userRepo.findAll();
    }

    @GetMapping("/users")
    @PreAuthorize("hasRole('SUPER_ADMIN')")
    public List<UserEntity> listAllUsers() {
        return userRepo.findAll();
    }

    @PatchMapping("/users/{id}/role")
    @PreAuthorize("hasRole('SUPER_ADMIN')")
    public ResponseEntity<?> updateUserRole(@PathVariable Long id, @RequestBody Map<String, String> body) {
        UserEntity user = userRepo.findById(id).orElse(null);
        if (user == null) {
            return ResponseEntity.notFound().build();
        }
        String roleCode = body.getOrDefault("roleCode", "").trim().toUpperCase();
        RoleEntity newRole = roleRepo.findByCode(roleCode).orElse(null);
        if (newRole == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "Vai trò không hợp lệ: " + roleCode));
        }
        user.setRole(newRole);
        user.setTier(switch (roleCode) {
            case "SUPER_ADMIN" -> "Super Admin & SOC Root";
            case "SALES_CONSULTANT" -> "Sales Consultant VIP";
            case "INVENTORY_MANAGER" -> "Inventory & VIN Manager";
            default -> "VIP Platinum Member";
        });
        return ResponseEntity.ok(userRepo.save(user));
    }

    @GetMapping("/after-sales")
    @PreAuthorize("hasAnyRole('SUPER_ADMIN','SALES_CONSULTANT')")
    public List<AfterSalesCareEntity> listAfterSales() {
        return afterSalesRepo.findAllByOrderByDueDateAsc();
    }
}
