// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { WeatherPort, WeatherZoneEntity } from '@/domain/ports/weather-port'

export class GetWeatherForecastUseCase {
  constructor(private weatherPort: WeatherPort) {}

  async execute(htxProfileId: string): Promise<WeatherZoneEntity[]> {
    return this.weatherPort.getWeatherForParcels(htxProfileId)
  }
}
