// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import type { DiseaseModel } from '../select-disease-model'

export interface DiseaseDetectionResult {
  /** null only when `uncertain`: the model gave no name. */
  disease_name: string | null;
  confidence_score: number;
  uncertain: boolean;
  /** The tea model version that answered; null for the general model or an older disease-api. */
  model_version: string | null;
  // AI INVARIANT: MUST NOT CONTAIN treatment OR recommendation
}

export interface DiseaseDetectionPort {
  /**
   * Predicts crop disease from an image with the given model.
   * Throws an error if the AI service or that model is unavailable; never falls back to another model.
   */
  predict(imageBlob: Blob, model: DiseaseModel): Promise<DiseaseDetectionResult>;
}
