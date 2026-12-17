package com.agri.query.service;

import com.agri.query.dto.CropAnalysisResponse;
import com.agri.query.entity.User;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

public interface CropAnalysisService {

    CropAnalysisResponse analyzeImage(MultipartFile file, String crop, String growthStage,
                                      String language, String notes, Integer plotId);

    List<CropAnalysisResponse> getAnalysisHistory(User user);
}
