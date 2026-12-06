// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

// Always test at UTC: this machine may sit in Vietnam's zone, where a browser-local day equals the
// Vietnam day and wrong code passes; CI already runs at UTC.
process.env.TZ = 'UTC';

const nextJest = require('next/jest');

const createJestConfig = nextJest({
  dir: './',
});

const customJestConfig = {
  setupFilesAfterEnv: ['<rootDir>/jest.setup.js'],
  testEnvironment: 'jest-environment-jsdom',
  moduleNameMapper: {
    '^@/(.*)$': '<rootDir>/src/$1',
    '^react-markdown$': '<rootDir>/__tests__/__mocks__/react-markdown.tsx',
    '^remark-gfm$': '<rootDir>/__tests__/__mocks__/remark-plugin.ts',
    '^remark-breaks$': '<rootDir>/__tests__/__mocks__/remark-plugin.ts',
  },
  testPathIgnorePatterns: ['<rootDir>/.next/', '<rootDir>/node_modules/', '<rootDir>/tests/e2e/', '<rootDir>/e2e/', '<rootDir>/__tests__/__mocks__/', '\\.fixture\\.ts$'],
  modulePathIgnorePatterns: ['<rootDir>/.next/']
};

module.exports = createJestConfig(customJestConfig);
