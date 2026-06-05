package com.chuanliang.customer.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.customer.dto.CustomerCreateRequest;
import com.chuanliang.customer.dto.CustomerResponse;
import com.chuanliang.customer.dto.CustomerUpdateRequest;
import com.chuanliang.customer.entity.CustomerFinance;
import com.chuanliang.customer.entity.CustomerSpecialRequirement;
import com.chuanliang.customer.entity.DeliveryAddress;
import com.chuanliang.customer.repository.CustomerSpecialRequirementRepository;
import com.chuanliang.customer.repository.DeliveryAddressRepository;
import com.chuanliang.customer.service.CustomerService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/v1/customers")
@RequiredArgsConstructor
public class CustomerController {

    private final CustomerService customerService;
    private final DeliveryAddressRepository deliveryAddressRepository;
    private final CustomerSpecialRequirementRepository customerSpecialRequirementRepository;

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public ApiResponse<CustomerResponse> createCustomer(@Valid @RequestBody CustomerCreateRequest request) {
        log.info("POST /api/v1/customers - Creating customer");
        CustomerResponse response = customerService.createCustomer(request);
        return ApiResponse.success(response);
    }

    @GetMapping
    public ApiResponse<PageResult<CustomerResponse>> listCustomers(
            @RequestParam(required = false) String keyword,
            @RequestParam(required = false) String level,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int size) {
        log.info("GET /api/v1/customers - Listing customers: keyword={}, level={}, page={}, size={}",
                keyword, level, page, size);
        Pageable pageable = PageRequest.of(page, size, Sort.by(Sort.Direction.DESC, "createdAt"));
        Page<CustomerResponse> result = customerService.listCustomers(keyword, level, pageable);
        return ApiResponse.success(PageResult.from(result));
    }

    @GetMapping("/{customerNo}")
    public ApiResponse<CustomerResponse> getCustomer(@PathVariable String customerNo) {
        log.info("GET /api/v1/customers/{} - Fetching customer", customerNo);
        CustomerResponse response = customerService.getCustomerByNo(customerNo);
        return ApiResponse.success(response);
    }

    @PutMapping("/{id}")
    public ApiResponse<CustomerResponse> updateCustomer(
            @PathVariable Long id,
            @RequestBody CustomerUpdateRequest request) {
        log.info("PUT /api/v1/customers/{} - Updating customer", id);
        CustomerResponse response = customerService.updateCustomer(id, request);
        return ApiResponse.success(response);
    }

    @DeleteMapping("/{id}")
    public ApiResponse<Void> deleteCustomer(@PathVariable Long id) {
        log.info("DELETE /api/v1/customers/{} - Deleting customer", id);
        customerService.deleteCustomer(id);
        return ApiResponse.success(null);
    }

    @GetMapping("/{customerNo}/finance")
    public ApiResponse<CustomerFinance> getFinance(@PathVariable String customerNo) {
        log.info("GET /api/v1/customers/{}/finance - Fetching finance info", customerNo);
        CustomerResponse customer = customerService.getCustomerByNo(customerNo);
        CustomerFinance finance = customerService.getFinance(customer.getId());
        return ApiResponse.success(finance);
    }

    @GetMapping("/{customerNo}/addresses")
    public ApiResponse<List<DeliveryAddress>> getAddresses(@PathVariable String customerNo) {
        log.info("GET /api/v1/customers/{}/addresses - Fetching addresses", customerNo);
        CustomerResponse customer = customerService.getCustomerByNo(customerNo);
        List<DeliveryAddress> addresses = deliveryAddressRepository.findByCustomerId(customer.getId());
        return ApiResponse.success(addresses);
    }

    @PostMapping("/{customerNo}/addresses")
    @ResponseStatus(HttpStatus.CREATED)
    public ApiResponse<DeliveryAddress> addAddress(
            @PathVariable String customerNo,
            @RequestBody DeliveryAddress address) {
        log.info("POST /api/v1/customers/{}/addresses - Adding address", customerNo);
        CustomerResponse customer = customerService.getCustomerByNo(customerNo);
        address.setCustomerId(customer.getId());
        if (Boolean.TRUE.equals(address.getIsDefault())) {
            deliveryAddressRepository.findByCustomerIdAndIsDefaultTrue(customer.getId())
                    .ifPresent(existing -> {
                        existing.setIsDefault(false);
                        deliveryAddressRepository.save(existing);
                    });
        }
        DeliveryAddress saved = deliveryAddressRepository.save(address);
        return ApiResponse.success(saved);
    }

    @GetMapping("/{customerNo}/requirements")
    public ApiResponse<List<CustomerSpecialRequirement>> getRequirements(@PathVariable String customerNo) {
        log.info("GET /api/v1/customers/{}/requirements - Fetching requirements", customerNo);
        CustomerResponse customer = customerService.getCustomerByNo(customerNo);
        List<CustomerSpecialRequirement> requirements =
                customerSpecialRequirementRepository.findByCustomerId(customer.getId());
        return ApiResponse.success(requirements);
    }

    @PostMapping("/{customerNo}/requirements")
    @ResponseStatus(HttpStatus.CREATED)
    public ApiResponse<CustomerSpecialRequirement> addRequirement(
            @PathVariable String customerNo,
            @RequestBody CustomerSpecialRequirement requirement) {
        log.info("POST /api/v1/customers/{}/requirements - Adding requirement", customerNo);
        CustomerResponse customer = customerService.getCustomerByNo(customerNo);
        requirement.setCustomerId(customer.getId());
        CustomerSpecialRequirement saved = customerSpecialRequirementRepository.save(requirement);
        return ApiResponse.success(saved);
    }
}
