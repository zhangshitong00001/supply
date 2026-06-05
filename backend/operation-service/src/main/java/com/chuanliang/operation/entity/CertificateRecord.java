package com.chuanliang.operation.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.time.LocalDate;
import java.time.LocalDateTime;

@Entity
@Table(name = "certificate_record")
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class CertificateRecord extends BaseEntity {

    @Column(length = 32)
    private String businessNo;

    @Column(length = 100)
    private String certificateType;

    @Column(length = 100)
    private String certificateNo;

    private LocalDate applyDate;

    private LocalDate issueDate;

    private LocalDate expiryDate;

    @Column(length = 200)
    private String issuingAuthority;

    @Builder.Default
    private Boolean isVerified = false;

    private LocalDate verifiedDate;

    @Column(length = 32)
    private String matchBusinessNo;

    @Column(columnDefinition = "TEXT")
    private String certificateUrl;

    @Column(length = 50)
    @Builder.Default
    private String status = "PENDING";
}
