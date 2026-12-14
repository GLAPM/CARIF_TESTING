package com.carif.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.Instant;
import java.time.LocalDate;

@Entity
@Table(name = "after_sales_care")
public class AfterSalesCareEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "order_id")
    private Long orderId;

    @Column(name = "vehicle_inventory_id")
    private Long vehicleInventoryId;

    @Column(name = "user_id")
    private Long userId;

    @Column(name = "care_type", nullable = false, length = 30)
    private String careType;

    @Column(name = "customer_name", nullable = false, length = 150)
    private String customerName;

    @Column(name = "customer_phone", nullable = false, length = 20)
    private String customerPhone;

    @Column(name = "car_label", nullable = false, length = 150)
    private String carLabel;

    @Column(name = "milestone_or_gift", nullable = false, length = 255)
    private String milestoneOrGift;

    @Column(name = "due_date", nullable = false)
    private LocalDate dueDate;

    @Column(name = "estimated_fee_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal estimatedFeeVnd = BigDecimal.ZERO;

    @Column(name = "status", nullable = false, length = 20)
    private String status = "DUE";

    @Column(name = "notes", columnDefinition = "text")
    private String notes;

    @Column(name = "created_at", nullable = false, updatable = false, insertable = false)
    private Instant createdAt;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public Long getOrderId() { return orderId; }
    public void setOrderId(Long orderId) { this.orderId = orderId; }
    public Long getVehicleInventoryId() { return vehicleInventoryId; }
    public void setVehicleInventoryId(Long vehicleInventoryId) { this.vehicleInventoryId = vehicleInventoryId; }
    public Long getUserId() { return userId; }
    public void setUserId(Long userId) { this.userId = userId; }
    public String getCareType() { return careType; }
    public void setCareType(String careType) { this.careType = careType; }
    public String getCustomerName() { return customerName; }
    public void setCustomerName(String customerName) { this.customerName = customerName; }
    public String getCustomerPhone() { return customerPhone; }
    public void setCustomerPhone(String customerPhone) { this.customerPhone = customerPhone; }
    public String getCarLabel() { return carLabel; }
    public void setCarLabel(String carLabel) { this.carLabel = carLabel; }
    public String getMilestoneOrGift() { return milestoneOrGift; }
    public void setMilestoneOrGift(String milestoneOrGift) { this.milestoneOrGift = milestoneOrGift; }
    public LocalDate getDueDate() { return dueDate; }
    public void setDueDate(LocalDate dueDate) { this.dueDate = dueDate; }
    public BigDecimal getEstimatedFeeVnd() { return estimatedFeeVnd; }
    public void setEstimatedFeeVnd(BigDecimal estimatedFeeVnd) { this.estimatedFeeVnd = estimatedFeeVnd; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public String getNotes() { return notes; }
    public void setNotes(String notes) { this.notes = notes; }
    public Instant getCreatedAt() { return createdAt; }
}
