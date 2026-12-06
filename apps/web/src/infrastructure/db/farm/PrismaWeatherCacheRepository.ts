// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { WeatherCachePort } from '@/domain/farm/ports/WeatherCachePort';
import { WeatherData } from '@/domain/farm/models/WeatherData';
import { prisma } from '@/infrastructure/db/prisma.client';

export class PrismaWeatherCacheRepository implements WeatherCachePort {
  async findNearest(parcelId: string, date: Date): Promise<WeatherData | null> {
    const record = await prisma.weatherCache.findFirst({
      where: {
        parcel_id: parcelId,
        recorded_at: {
          // Looking for exactly the noon of the date
          equals: date,
        },
      },
    });

    if (!record) return null;

    return {
      condition: record.condition,
      temperature_c: record.temperature_c,
      precipitation_mm: record.precipitation_mm,
      humidity_pct: record.humidity_pct,
    };
  }
}
