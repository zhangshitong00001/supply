package com.chuanliang.finance.repository;

import com.chuanliang.finance.entity.ForeignExchange;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ForeignExchangeRepository extends JpaRepository<ForeignExchange, Long>,
        JpaSpecificationExecutor<ForeignExchange> {

    List<ForeignExchange> findByBusinessNo(String businessNo);
}
