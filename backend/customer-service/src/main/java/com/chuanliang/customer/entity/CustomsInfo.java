package com.chuanliang.customer.entity;

import jakarta.persistence.*;
import lombok.*;

import java.math.BigDecimal;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
@Entity
@Table(name = "customs_info")
public class CustomsInfo {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "hs_code", nullable = false, unique = true, length = 32)
    private String hsCode;

    @Column(name = "product_name_cn", length = 255)
    private String productNameCn;

    @Column(name = "product_name_en", length = 255)
    private String productNameEn;

    @Column(name = "supervision_conditions", length = 512)
    private String supervisionConditions;

    @Column(name = "required_documents", columnDefinition = "TEXT")
    private String requiredDocuments;

    @Column(name = "origin_country", length = 128)
    private String originCountry;

    @Column(name = "import_tax_rate", precision = 10, scale = 4)
    private BigDecimal importTaxRate;

    @Column(name = "export_tax_rate", precision = 10, scale = 4)
    private BigDecimal exportTaxRate;

    @Column(name = "vat_rate", precision = 10, scale = 4)
    private BigDecimal vatRate;

    @Column(name = "consumption_tax_rate", precision = 10, scale = 4)
    private BigDecimal consumptionTaxRate;

    @Column(name = "unit", length = 32)
    private String unit;

    @Column(name = "is_active")
    @Builder.Default
    private Boolean isActive = true;
}
