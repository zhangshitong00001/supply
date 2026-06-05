package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.CustomsDeclarationItem;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface CustomsDeclarationItemRepository extends JpaRepository<CustomsDeclarationItem, Long> {

    List<CustomsDeclarationItem> findByDeclarationId(Long declarationId);
}
