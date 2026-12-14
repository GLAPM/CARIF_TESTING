package com.carif.config;

import com.carif.entity.RoleEntity;
import com.carif.entity.UserEntity;
import com.carif.repository.RoleRepository;
import com.carif.repository.UserRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

/**
 * Synchronizes the 4 RBAC roles and default sample accounts on startup,
 * guaranteeing BCrypt password hashes match "123456" via the active PasswordEncoder.
 */
@Component
public class CarifDataInitializer implements CommandLineRunner {

    private final RoleRepository roleRepo;
    private final UserRepository userRepo;
    private final PasswordEncoder passwordEncoder;

    public CarifDataInitializer(RoleRepository roleRepo,
                                UserRepository userRepo,
                                PasswordEncoder passwordEncoder) {
        this.roleRepo = roleRepo;
        this.userRepo = userRepo;
        this.passwordEncoder = passwordEncoder;
    }

    @Override
    @Transactional
    public void run(String... args) {
        RoleEntity customerRole = ensureRole(
                "CUSTOMER",
                "Khách hàng Showroom",
                "Người dùng thường truy cập trang công khai, cấu hình xe 3D và hồ sơ cá nhân. Bị chặn HTTP 403 khi truy cập /admin."
        );
        RoleEntity superAdminRole = ensureRole(
                "SUPER_ADMIN",
                "Super Admin & SOC Root",
                "Quản trị tối cao (ẩn danh) - Toàn quyền vận hành CRM, Kho VIN, Cấu hình 3D, Đơn cọc, Tài chính, Phân quyền và SOC SIEM."
        );
        RoleEntity salesRole = ensureRole(
                "SALES_CONSULTANT",
                "Chuyên Viên Sales VIP",
                "Chỉ truy cập phân hệ CRM (Cơ hội & Pipeline, Lịch lái thử, Báo giá lăn bánh, Đơn hàng, Khách hàng, Chăm sóc sau bán). Bị chặn 403 ở Kho VIN & SOC."
        );
        RoleEntity inventoryRole = ensureRole(
                "INVENTORY_MANAGER",
                "Quản Lý Kho VIN",
                "Chỉ truy cập Kho xe VIN, Cấu hình 3D và Danh mục thương hiệu. Bị chặn 403 ở Đơn hàng tài chính & SOC."
        );

        ensureSampleUser("admin.soc@carif.vn", "Super Admin", "0901234567", "Super Admin & SOC Root", superAdminRole, true);
        ensureSampleUser("sales@carif.vn", "Chuyên Viên Sales VIP", "0902345678", "Sales Consultant VIP", salesRole, false);
        ensureSampleUser("warehouse@carif.vn", "Quản Lý Kho VIN", "0903456789", "Inventory & VIN Manager", inventoryRole, false);
        ensureSampleUser("customer@carif.vn", "Khách VIP Showroom", "0988776655", "VIP Platinum Member", customerRole, false);
    }

    private RoleEntity ensureRole(String code, String name, String description) {
        return roleRepo.findByCode(code).map(existing -> {
            existing.setName(name);
            existing.setDescription(description);
            return roleRepo.save(existing);
        }).orElseGet(() -> {
            RoleEntity r = new RoleEntity();
            r.setCode(code);
            r.setName(name);
            r.setDescription(description);
            return roleRepo.save(r);
        });
    }

    private void ensureSampleUser(String email,
                                  String fullName,
                                  String phone,
                                  String tier,
                                  RoleEntity role,
                                  boolean forceNameSync) {
        UserEntity user = userRepo.findByEmailIgnoreCase(email).orElse(null);
        if (user == null) {
            user = new UserEntity();
            user.setEmail(email);
            user.setFullName(fullName);
            user.setPhone(phone);
            user.setRole(role);
            user.setTier(tier);
            user.setPasswordHash(passwordEncoder.encode("123456"));
            user.setFailedLoginAttempts(0);
            user.setLocked(false);
            user.setLockedUntil(null);
            user.setActive(true);
            userRepo.save(user);
            return;
        }

        boolean changed = false;
        if (forceNameSync && !fullName.equals(user.getFullName())) {
            user.setFullName(fullName);
            changed = true;
        }
        if (user.getRole() == null || !role.getCode().equals(user.getRole().getCode())) {
            user.setRole(role);
            changed = true;
        }
        if (user.getPasswordHash() == null || !passwordEncoder.matches("123456", user.getPasswordHash())) {
            user.setPasswordHash(passwordEncoder.encode("123456"));
            changed = true;
        }
        if (user.getFailedLoginAttempts() != 0 || user.isLocked() || user.getLockedUntil() != null || !user.isActive()) {
            user.setFailedLoginAttempts(0);
            user.setLocked(false);
            user.setLockedUntil(null);
            user.setActive(true);
            changed = true;
        }
        if (changed) {
            userRepo.save(user);
        }
    }
}
