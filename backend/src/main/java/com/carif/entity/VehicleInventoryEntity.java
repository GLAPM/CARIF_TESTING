package com.carif.entity;

import jakarta.persistence.*;
import java.time.Instant;
import java.time.LocalDateTime;

@Entity
@Table(name = "vehicle_inventory")
public class VehicleInventoryEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "car_variant_id", nullable = false)
    private CarVariantEntity carVariant;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "car_3d_config_id")
    private Car3dConfigEntity car3dConfig;

    @Column(name = "vin_number", nullable = false, unique = true, length = 32)
    private String vinNumber;

    @Column(name = "branch_code", nullable = false, length = 20)
    private String branchCode;

    @Column(name = "branch_name", nullable = false, length = 150)
    private String branchName;

    @Column(name = "warehouse_zone", length = 80)
    private String warehouseZone;

    @Column(name = "exterior_color", nullable = false, length = 100)
    private String exteriorColor;

    @Column(name = "interior_color", nullable = false, length = 100)
    private String interiorColor;

    @Column(name = "mileage_km", nullable = false)
    private int mileageKm = 0;

    @Column(name = "status", nullable = false, length = 20)
    private String status = "AVAILABLE";

    @Column(name = "hold_until")
    private LocalDateTime holdUntil;

    @Column(name = "created_at", nullable = false, updatable = false, insertable = false)
    private Instant createdAt;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public CarVariantEntity getCarVariant() { return carVariant; }
    public void setCarVariant(CarVariantEntity carVariant) { this.carVariant = carVariant; }
    public Car3dConfigEntity getCar3dConfig() { return car3dConfig; }
    public void setCar3dConfig(Car3dConfigEntity car3dConfig) { this.car3dConfig = car3dConfig; }
    public String getVinNumber() { return vinNumber; }
    public void setVinNumber(String vinNumber) { this.vinNumber = vinNumber; }
    public String getBranchCode() { return branchCode; }
    public void setBranchCode(String branchCode) { this.branchCode = branchCode; }
    public String getBranchName() { return branchName; }
    public void setBranchName(String branchName) { this.branchName = branchName; }
    public String getWarehouseZone() { return warehouseZone; }
    public void setWarehouseZone(String warehouseZone) { this.warehouseZone = warehouseZone; }
    public String getExteriorColor() { return exteriorColor; }
    public void setExteriorColor(String exteriorColor) { this.exteriorColor = exteriorColor; }
    public String getInteriorColor() { return interiorColor; }
    public void setInteriorColor(String interiorColor) { this.interiorColor = interiorColor; }
    public int getMileageKm() { return mileageKm; }
    public void setMileageKm(int mileageKm) { this.mileageKm = mileageKm; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public LocalDateTime getHoldUntil() { return holdUntil; }
    public void setHoldUntil(LocalDateTime holdUntil) { this.holdUntil = holdUntil; }
    public Instant getCreatedAt() { return createdAt; }
}
