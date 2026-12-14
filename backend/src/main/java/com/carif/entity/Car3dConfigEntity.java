package com.carif.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;

@Entity
@Table(name = "car_3d_configs")
public class Car3dConfigEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "car_model_id", nullable = false)
    private CarModelEntity carModel;

    @Column(name = "config_code", nullable = false, unique = true, length = 60)
    private String configCode;

    @Column(name = "color_name", nullable = false, length = 100)
    private String colorName;

    @Column(name = "color_code", nullable = false, length = 40)
    private String colorCode;

    @Column(name = "color_hex", nullable = false, length = 20)
    private String colorHex;

    @Column(name = "wheel_name", nullable = false, length = 150)
    private String wheelName;

    @Column(name = "caliper_name", nullable = false, length = 100)
    private String caliperName;

    @Column(name = "interior_name", nullable = false, length = 150)
    private String interiorName;

    @Column(name = "glb_model_path", nullable = false, length = 500)
    private String glbModelPath;

    @Column(name = "paint_keyword", nullable = false, length = 60)
    private String paintKeyword = "carpaint";

    @Column(name = "model_scale", nullable = false, length = 40)
    private String modelScale = "100 100 100";

    @Column(name = "option_price_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal optionPriceVnd = BigDecimal.ZERO;

    @Column(name = "is_default", nullable = false)
    private boolean defaultConfig = false;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public CarModelEntity getCarModel() { return carModel; }
    public void setCarModel(CarModelEntity carModel) { this.carModel = carModel; }
    public String getConfigCode() { return configCode; }
    public void setConfigCode(String configCode) { this.configCode = configCode; }
    public String getColorName() { return colorName; }
    public void setColorName(String colorName) { this.colorName = colorName; }
    public String getColorCode() { return colorCode; }
    public void setColorCode(String colorCode) { this.colorCode = colorCode; }
    public String getColorHex() { return colorHex; }
    public void setColorHex(String colorHex) { this.colorHex = colorHex; }
    public String getWheelName() { return wheelName; }
    public void setWheelName(String wheelName) { this.wheelName = wheelName; }
    public String getCaliperName() { return caliperName; }
    public void setCaliperName(String caliperName) { this.caliperName = caliperName; }
    public String getInteriorName() { return interiorName; }
    public void setInteriorName(String interiorName) { this.interiorName = interiorName; }
    public String getGlbModelPath() { return glbModelPath; }
    public void setGlbModelPath(String glbModelPath) { this.glbModelPath = glbModelPath; }
    public String getPaintKeyword() { return paintKeyword; }
    public void setPaintKeyword(String paintKeyword) { this.paintKeyword = paintKeyword; }
    public String getModelScale() { return modelScale; }
    public void setModelScale(String modelScale) { this.modelScale = modelScale; }
    public BigDecimal getOptionPriceVnd() { return optionPriceVnd; }
    public void setOptionPriceVnd(BigDecimal optionPriceVnd) { this.optionPriceVnd = optionPriceVnd; }
    public boolean isDefaultConfig() { return defaultConfig; }
    public void setDefaultConfig(boolean defaultConfig) { this.defaultConfig = defaultConfig; }
}
