package com.chuanliang.customer.repository;

import com.chuanliang.customer.entity.CustomsInfo;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface CustomsInfoRepository extends JpaRepository<CustomsInfo, Long> {

    Optional<CustomsInfo> findByHsCode(String hsCode);

    List<CustomsInfo> findByOriginCountryAndHsCode(String originCountry, String hsCode);

    @Query("SELECT c FROM CustomsInfo c WHERE " +
            "LOWER(c.hsCode) LIKE LOWER(CONCAT('%', :keyword, '%')) OR " +
            "LOWER(c.productNameCn) LIKE LOWER(CONCAT('%', :keyword, '%')) OR " +
            "LOWER(c.productNameEn) LIKE LOWER(CONCAT('%', :keyword, '%'))")
    Page<CustomsInfo> searchByKeyword(@Param("keyword") String keyword, Pageable pageable);
}
