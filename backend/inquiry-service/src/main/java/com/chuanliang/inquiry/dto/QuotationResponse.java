package com.chuanliang.inquiry.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class QuotationResponse {

    private Long id;

    private String quotationNo;

    private Long customerId;

    private String inquiryIds;

    private BigDecimal totalAmount;

    private String currency;

    private LocalDate validUntil;

    private String status;

    private Long salesId;

    private String content;

    private String fileUrl;

    private LocalDateTime createdAt;

    private LocalDateTime updatedAt;
}
