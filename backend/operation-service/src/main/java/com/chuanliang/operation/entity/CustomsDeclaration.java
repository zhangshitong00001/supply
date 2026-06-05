package com.chuanliang.operation.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "customs_declaration")
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class CustomsDeclaration extends BaseEntity {

    @Column(length = 32)
    private String businessNo;

    @Column(length = 100)
    private String declarationNo;

    @Column(length = 50)
    private String customsType;

    @Column(length = 100)
    private String port;

    @Column(length = 50)
    private String transportMode;

    @Column(length = 100)
    private String transportNo;

    @Column(precision = 10, scale = 3)
    private BigDecimal grossWeight;

    @Column(precision = 10, scale = 3)
    private BigDecimal netWeight;

    private Integer packageCount;

    @Column(length = 50)
    private String packageType;

    @Column(length = 100)
    private String containerNo;

    @Column(precision = 15, scale = 2)
    private BigDecimal declaredAmount;

    @Column(length = 10)
    @Builder.Default
    private String declaredCurrency = "CNY";

    @Column(precision = 15, scale = 2)
    private BigDecimal taxAmount;

    @Column(precision = 15, scale = 2)
    private BigDecimal dutyAmount;

    @Column(precision = 15, scale = 2)
    private BigDecimal vatAmount;

    @Column(length = 50)
    @Builder.Default
    private String taxPaymentStatus = "PENDING";

    @Builder.Default
    private Boolean taxConfirmationSent = false;

    private LocalDateTime taxConfirmedAt;

    @Column(columnDefinition = "TEXT")
    private String taxPdfUrl;

    @Column(columnDefinition = "TEXT")
    private String declarationPdfUrl;

    @Column(length = 50)
    @Builder.Default
    private String customsStatus = "PENDING";

    @Column(columnDefinition = "TEXT")
    private String customsCallbackData;

    @Builder.Default
    private Boolean isSyncedToCloud = false;

    private LocalDateTime syncedAt;
}
