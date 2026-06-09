/* =============================================================================
 * Chuanliang Supply Chain System — ESLint Configuration (Frontend)
 * =============================================================================
 * Extends recommended TypeScript and React rulesets.
 * Run: npm run lint
 * ============================================================================= */

module.exports = {
  root: true,
  env: {
    browser: true,
    es2022: true,
    node: true,
  },
  extends: [
    'eslint:recommended',
    'plugin:@typescript-eslint/recommended',
    'plugin:react/recommended',
    'plugin:react-hooks/recommended',
  ],
  parser: '@typescript-eslint/parser',
  parserOptions: {
    ecmaVersion: 'latest',
    sourceType: 'module',
    ecmaFeatures: {
      jsx: true,
    },
  },
  plugins: [
    '@typescript-eslint',
    'react',
    'react-hooks',
    'react-refresh',
  ],
  settings: {
    react: {
      version: 'detect',
    },
  },
  rules: {
    // TypeScript
    '@typescript-eslint/no-unused-vars': ['warn', { argsIgnorePattern: '^_' }],
    '@typescript-eslint/no-explicit-any': 'warn',
    '@typescript-eslint/explicit-function-return-type': 'off',
    '@typescript-eslint/consistent-type-imports': ['warn', { prefer: 'type-imports' }],

    // React
    'react/react-in-jsx-scope': 'off',                // Not needed with React 17+
    'react/prop-types': 'off',                         // TypeScript handles this
    'react/jsx-curly-brace-presence': ['warn', { props: 'never', children: 'never' }],
    'react/self-closing-comp': 'warn',
    'react-refresh/only-export-components': ['warn', { allowConstantExport: true }],

    // General
    'no-console': ['warn', { allow: ['warn', 'error'] }],
    'no-debugger': 'error',
    'prefer-const': 'warn',
    'no-var': 'error',

    // Whitespace
    'no-trailing-spaces': 'warn',
    'eol-last': ['warn', 'always'],
  },
  ignorePatterns: [
    'dist/',
    'node_modules/',
    '*.js',           // .cjs config files excepted
  ],
  overrides: [
    {
      files: ['*.cjs'],
      env: { node: true },
    },
  ],
};
