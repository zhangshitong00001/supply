package com.chuanliang.operation.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Entity
@Table(name = "international_transport")
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class InternationalTransport extends BaseEntity {

    @Column(length = 32)
    private String businessNo;

    @Column(length = 100)
    private String transportNo;

    @Column(length = 200)
    private String carrier;

    @Column(length = 200)
    private String vesselName;

    @Column(length = 50)
    private String voyageNo;

    @Column(length = 50)
    private String flightNo;

    @Column(length = 50)
    private String containerType;

    @Column(length = 100)
    private String containerNo;

    @Column(length = 100)
    private String sealNo;

    @Column(length = 100)
    private String portOfLoading;

    @Column(length = 100)
    private String portOfDischarge;

    private LocalDate etd;

    private LocalDate eta;

    private LocalDate actualEtd;

    private LocalDate actualEta;

    @Column(precision = 15, scale = 2)
    private BigDecimal freightCharge;

    @Column(length = 10)
    @Builder.Default
    private String freightCurrency = "CNY";

    @Column(precision = 15, scale = 2)
    private BigDecimal localCharge;

    @Column(precision = 15, scale = 2)
    private BigDecimal otherCharge;

    @Builder.Default
    private Boolean isFreightConfirmed = false;

    private LocalDateTime freightConfirmedAt;

    private Long supplierId;

    @Column(length = 50)
    @Builder.Default
    private String status = "PENDING";
}
