// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { WeatherData } from '../models/WeatherData';

export interface WeatherCachePort {
  findNearest(parcelId: string, date: Date): Promise<WeatherData | null>;
}
