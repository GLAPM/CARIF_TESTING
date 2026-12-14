package com.carif.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;

@Entity
@Table(name = "car_variants")
public class CarVariantEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "car_model_id", nullable = false)
    private CarModelEntity carModel;

    @Column(name = "sku", nullable = false, unique = true, length = 60)
    private String sku;

    @Column(name = "variant_code", nullable = false, unique = true, length = 80)
    private String variantCode;

    @Column(name = "variant_name", nullable = false, length = 150)
    private String variantName;

    @Column(name = "price_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal priceVnd;

    @Column(name = "engine_spec", nullable = false, length = 255)
    private String engineSpec;

    @Column(name = "horsepower", nullable = false)
    private int horsepower;

    @Column(name = "torque_nm", nullable = false)
    private int torqueNm;

    @Column(name = "acceleration_sec", nullable = false, precision = 4, scale = 1)
    private BigDecimal accelerationSec;

    @Column(name = "top_speed_kmh", nullable = false)
    private int topSpeedKmh;

    @Column(name = "transmission", nullable = false, length = 150)
    private String transmission;

    @Column(name = "drivetrain", nullable = false, length = 150)
    private String drivetrain;

    @Column(name = "seats", nullable = false)
    private int seats = 4;

    @Column(name = "is_default", nullable = false)
    private boolean defaultVariant = false;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public CarModelEntity getCarModel() { return carModel; }
    public void setCarModel(CarModelEntity carModel) { this.carModel = carModel; }
    public String getSku() { return sku; }
    public void setSku(String sku) { this.sku = sku; }
    public String getVariantCode() { return variantCode; }
    public void setVariantCode(String variantCode) { this.variantCode = variantCode; }
    public String getVariantName() { return variantName; }
    public void setVariantName(String variantName) { this.variantName = variantName; }
    public BigDecimal getPriceVnd() { return priceVnd; }
    public void setPriceVnd(BigDecimal priceVnd) { this.priceVnd = priceVnd; }
    public String getEngineSpec() { return engineSpec; }
    public void setEngineSpec(String engineSpec) { this.engineSpec = engineSpec; }
    public int getHorsepower() { return horsepower; }
    public void setHorsepower(int horsepower) { this.horsepower = horsepower; }
    public int getTorqueNm() { return torqueNm; }
    public void setTorqueNm(int torqueNm) { this.torqueNm = torqueNm; }
    public BigDecimal getAccelerationSec() { return accelerationSec; }
    public void setAccelerationSec(BigDecimal accelerationSec) { this.accelerationSec = accelerationSec; }
    public int getTopSpeedKmh() { return topSpeedKmh; }
    public void setTopSpeedKmh(int topSpeedKmh) { this.topSpeedKmh = topSpeedKmh; }
    public String getTransmission() { return transmission; }
    public void setTransmission(String transmission) { this.transmission = transmission; }
    public String getDrivetrain() { return drivetrain; }
    public void setDrivetrain(String drivetrain) { this.drivetrain = drivetrain; }
    public int getSeats() { return seats; }
    public void setSeats(int seats) { this.seats = seats; }
    public boolean isDefaultVariant() { return defaultVariant; }
    public void setDefaultVariant(boolean defaultVariant) { this.defaultVariant = defaultVariant; }
}
