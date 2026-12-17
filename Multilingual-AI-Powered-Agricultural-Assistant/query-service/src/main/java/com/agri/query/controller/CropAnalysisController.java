package com.agri.query.controller;

import com.agri.query.dto.CropAnalysisResponse;
import com.agri.query.entity.User;
import com.agri.query.service.AuthService;
import com.agri.query.service.CropAnalysisService;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/crop-analysis")
public class CropAnalysisController {

    private final CropAnalysisService cropAnalysisService;
    private final AuthService authService;

    public CropAnalysisController(CropAnalysisService cropAnalysisService, AuthService authService) {
        this.cropAnalysisService = cropAnalysisService;
        this.authService = authService;
    }

    @PostMapping(consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    public ResponseEntity<?> analyzeCropImage(
            @RequestParam("image") MultipartFile image,
            @RequestParam(value = "crop", required = false, defaultValue = "Rice / Paddy") String crop,
            @RequestParam(value = "growthStage", required = false, defaultValue = "Vegetative / Tillering") String growthStage,
            @RequestParam(value = "language", required = false, defaultValue = "en") String language,
            @RequestParam(value = "notes", required = false) String notes,
            @RequestParam(value = "plotId", required = false) Integer plotId) {

        try {
            CropAnalysisResponse response = cropAnalysisService.analyzeImage(
                    image, crop, growthStage, language, notes, plotId);
            return ResponseEntity.ok(response);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Error analyzing crop photograph: " + e.getMessage()));
        }
    }

    @GetMapping("/history")
    public ResponseEntity<List<CropAnalysisResponse>> getAnalysisHistory() {
        User user = authService.getCurrentAuthenticatedUser().orElse(null);
        List<CropAnalysisResponse> history = cropAnalysisService.getAnalysisHistory(user);
        return ResponseEntity.ok(history);
    }
}
