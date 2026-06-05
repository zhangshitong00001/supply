package com.chuanliang.operation.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDate;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class BusinessOrderQueryRequest {

    private String status;
    private Long customerId;
    private Long operatorId;
    private String keyword;
    private LocalDate startDate;
    private LocalDate endDate;
    private String businessType;
}
