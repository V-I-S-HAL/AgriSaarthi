package com.agri.query.repository;

import com.agri.query.entity.CropImageAnalysis;
import com.agri.query.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface CropImageAnalysisRepository extends JpaRepository<CropImageAnalysis, Integer> {

    List<CropImageAnalysis> findByUserOrderByCreatedAtDesc(User user);

    List<CropImageAnalysis> findTop10ByOrderByCreatedAtDesc();
}
