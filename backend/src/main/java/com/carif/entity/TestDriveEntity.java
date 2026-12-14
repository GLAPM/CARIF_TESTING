package com.carif.entity;

import jakarta.persistence.*;
import java.time.Instant;
import java.time.LocalDate;

@Entity
@Table(name = "test_drives")
public class TestDriveEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "booking_code", nullable = false, unique = true, length = 50)
    private String bookingCode;

    @Column(name = "user_id")
    private Long userId;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "car_model_id", nullable = false)
    private CarModelEntity carModel;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "vehicle_inventory_id")
    private VehicleInventoryEntity vehicleInventory;

    @Column(name = "handled_by")
    private Long handledBy;

    @Column(name = "customer_name", nullable = false, length = 150)
    private String customerName;

    @Column(name = "customer_phone", nullable = false, length = 20)
    private String customerPhone;

    @Column(name = "customer_email", length = 150)
    private String customerEmail;

    @Column(name = "driver_license_no", length = 50)
    private String driverLicenseNo;

    @Column(name = "preferred_date", nullable = false)
    private LocalDate preferredDate;

    @Column(name = "preferred_time", nullable = false, length = 20)
    private String preferredTime = "09:30";

    @Column(name = "drive_location", nullable = false, length = 150)
    private String driveLocation = "AT_SHOWROOM";

    @Column(name = "status", nullable = false, length = 20)
    private String status = "PENDING";

    @Column(name = "notes", columnDefinition = "text")
    private String notes;

    @Column(name = "created_at", nullable = false, updatable = false, insertable = false)
    private Instant createdAt;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getBookingCode() { return bookingCode; }
    public void setBookingCode(String bookingCode) { this.bookingCode = bookingCode; }
    public Long getUserId() { return userId; }
    public void setUserId(Long userId) { this.userId = userId; }
    public CarModelEntity getCarModel() { return carModel; }
    public void setCarModel(CarModelEntity carModel) { this.carModel = carModel; }
    public VehicleInventoryEntity getVehicleInventory() { return vehicleInventory; }
    public void setVehicleInventory(VehicleInventoryEntity vehicleInventory) { this.vehicleInventory = vehicleInventory; }
    public Long getHandledBy() { return handledBy; }
    public void setHandledBy(Long handledBy) { this.handledBy = handledBy; }
    public String getCustomerName() { return customerName; }
    public void setCustomerName(String customerName) { this.customerName = customerName; }
    public String getCustomerPhone() { return customerPhone; }
    public void setCustomerPhone(String customerPhone) { this.customerPhone = customerPhone; }
    public String getCustomerEmail() { return customerEmail; }
    public void setCustomerEmail(String customerEmail) { this.customerEmail = customerEmail; }
    public String getDriverLicenseNo() { return driverLicenseNo; }
    public void setDriverLicenseNo(String driverLicenseNo) { this.driverLicenseNo = driverLicenseNo; }
    public LocalDate getPreferredDate() { return preferredDate; }
    public void setPreferredDate(LocalDate preferredDate) { this.preferredDate = preferredDate; }
    public String getPreferredTime() { return preferredTime; }
    public void setPreferredTime(String preferredTime) { this.preferredTime = preferredTime; }
    public String getDriveLocation() { return driveLocation; }
    public void setDriveLocation(String driveLocation) { this.driveLocation = driveLocation; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public String getNotes() { return notes; }
    public void setNotes(String notes) { this.notes = notes; }
    public Instant getCreatedAt() { return createdAt; }
}
