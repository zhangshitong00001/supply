package com.chuanliang.operation.entity;

import jakarta.persistence.*;
import lombok.*;

import java.time.LocalDateTime;

@Entity
@Table(name = "attachment")
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class Attachment {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, updatable = false)
    @Builder.Default
    private LocalDateTime createdAt = LocalDateTime.now();

    @Column(length = 32)
    private String businessNo;

    @Column(length = 20)
    private String attachmentType;

    @Column(length = 100)
    private String category;

    @Column(length = 500)
    private String fileName;

    private Long fileSize;

    @Column(columnDefinition = "TEXT")
    private String fileUrl;

    @Column(length = 500)
    private String productName;

    @Column(columnDefinition = "TEXT")
    private String tags;

    private Long uploadedBy;

    @PrePersist
    protected void onCreate() {
        if (createdAt == null) {
            createdAt = LocalDateTime.now();
        }
    }
}
