package com.chuanliang.inquiry.entity;

import jakarta.persistence.*;
import lombok.*;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "inquiry_detail", indexes = {
        @Index(name = "idx_id_inquiry_id", columnList = "inquiryId"),
        @Index(name = "idx_id_supplier_id", columnList = "supplierId"),
        @Index(name = "idx_id_operator_id", columnList = "operatorId")
})
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class InquiryDetail {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private Long inquiryId;

    @Column(length = 50)
    private String segmentType;

    @Column(length = 200)
    private String origin;

    @Column(length = 200)
    private String destination;

    @Column(precision = 10, scale = 3)
    private BigDecimal volume;

    @Column(precision = 10, scale = 3)
    private BigDecimal weight;

    @Column(length = 50)
    private String transportMode;

    @Column(precision = 15, scale = 2)
    private BigDecimal priceAmount;

    @Column(length = 10)
    @Builder.Default
    private String currency = "CNY";

    private Long supplierId;

    private Long operatorId;

    @Column(columnDefinition = "TEXT")
    private String quoteContent;

    @Builder.Default
    private Boolean isConfirmed = false;

    private LocalDateTime confirmedAt;

    private LocalDateTime createdAt;

    private LocalDateTime updatedAt;

    @PrePersist
    protected void onCreate() {
        this.createdAt = LocalDateTime.now();
        this.updatedAt = LocalDateTime.now();
    }

    @PreUpdate
    protected void onUpdate() {
        this.updatedAt = LocalDateTime.now();
    }
}
