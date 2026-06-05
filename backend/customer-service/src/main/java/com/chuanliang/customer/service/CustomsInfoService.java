package com.chuanliang.customer.service;

import com.chuanliang.customer.entity.CustomsInfo;
import com.chuanliang.customer.repository.CustomsInfoRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
@Transactional
public class CustomsInfoService {

    private final CustomsInfoRepository customsInfoRepository;

    @Transactional(readOnly = true)
    public Page<CustomsInfo> searchCustomsInfo(String keyword, Pageable pageable) {
        log.info("Searching customs info: keyword={}, page={}, size={}",
                keyword, pageable.getPageNumber(), pageable.getPageSize());
        return customsInfoRepository.searchByKeyword(keyword, pageable);
    }

    @Transactional(readOnly = true)
    public CustomsInfo getByHsCode(String hsCode) {
        log.info("Fetching customs info by HS code: {}", hsCode);
        return customsInfoRepository.findByHsCode(hsCode)
                .orElseThrow(() -> new RuntimeException("Customs info not found for HS code: " + hsCode));
    }

    @Transactional(readOnly = true)
    public List<CustomsInfo> queryByCountryAndHs(String originCountry, String hsCode) {
        log.info("Querying customs info: originCountry={}, hsCode={}", originCountry, hsCode);
        return customsInfoRepository.findByOriginCountryAndHsCode(originCountry, hsCode);
    }
}
