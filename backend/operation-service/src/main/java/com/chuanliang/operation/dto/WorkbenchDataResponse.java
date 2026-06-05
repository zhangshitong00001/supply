package com.chuanliang.operation.dto;

import com.chuanliang.operation.entity.BusinessOrder;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class WorkbenchDataResponse {

    private long pendingCount;
    private long abnormalCount;
    private long overdueCount;
    private long newInquiryCount;
    private List<BusinessOrderResponse> recentOrders;
}
