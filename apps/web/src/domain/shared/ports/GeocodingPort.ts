// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

export type GeocodingResult = {
  display_name: string
  lat: string
  lon: string
}

export interface GeocodingPort {
  search(query: string): Promise<GeocodingResult[]>
}
