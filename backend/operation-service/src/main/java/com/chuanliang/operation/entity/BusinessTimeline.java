package com.chuanliang.operation.entity;

import jakarta.persistence.*;
import lombok.*;

import java.time.LocalDateTime;

@Entity
@Table(name = "business_timeline")
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class BusinessTimeline {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, updatable = false)
    @Builder.Default
    private LocalDateTime createdAt = LocalDateTime.now();

    @Column(length = 32)
    private String businessNo;

    @Column(length = 100)
    private String nodeType;

    @Column(length = 50)
    @Builder.Default
    private String nodeStatus = "PENDING";

    private Long operatorId;

    @Column(length = 100)
    private String operatorName;

    @Column(columnDefinition = "TEXT")
    private String comment;

    @Column(columnDefinition = "TEXT")
    private String metadata;

    @PrePersist
    protected void onCreate() {
        if (createdAt == null) {
            createdAt = LocalDateTime.now();
        }
    }
}
