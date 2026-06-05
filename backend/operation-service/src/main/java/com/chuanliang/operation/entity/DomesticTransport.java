package com.chuanliang.operation.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "domestic_transport")
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class DomesticTransport extends BaseEntity {

    @Column(length = 32)
    private String businessNo;

    @Column(length = 50)
    @Builder.Default
    private String transportType = "TRUCK";

    @Column(length = 20)
    private String vehiclePlate;

    @Column(length = 50)
    private String vehicleType;

    @Column(length = 50)
    private String driverName;

    @Column(length = 30)
    private String driverPhone;

    @Column(columnDefinition = "TEXT")
    private String pickupAddress;

    @Column(length = 50)
    private String pickupContact;

    @Column(length = 30)
    private String pickupPhone;

    private LocalDateTime pickupTime;

    @Column(columnDefinition = "TEXT")
    private String deliveryAddress;

    @Column(length = 50)
    private String deliveryContact;

    @Column(length = 30)
    private String deliveryPhone;

    private LocalDateTime deliveryTime;

    private Integer packageCount;

    @Column(precision = 10, scale = 3)
    private BigDecimal weight;

    @Column(precision = 15, scale = 2)
    private BigDecimal estimatedFee;

    @Column(precision = 15, scale = 2)
    private BigDecimal actualFee;

    @Column(length = 10)
    private String currency;

    @Builder.Default
    private Boolean isCollection = false;

    @Column(precision = 15, scale = 2)
    private BigDecimal collectionAmount;

    @Builder.Default
    private Boolean isConfirmed = false;

    @Column(columnDefinition = "TEXT")
    private String podUrl;

    @Column(columnDefinition = "TEXT")
    private String cargoPhotoUrls;

    @Column(columnDefinition = "TEXT")
    private String abnormalPhotos;

    @Column(columnDefinition = "TEXT")
    private String abnormalDesc;

    private Long supplierId;

    @Column(length = 50)
    @Builder.Default
    private String status = "PENDING";
}
