
// Test IDs for the auth feature (login, register, logout).
// Used through React Native's `testID` prop on TouchableOpacity,
// Pressable, TextInput, Button, Switch, and other components.
//
// React Native uses `testID` (camelCase, no dash), not `data-testid`:
//   import { LOGIN } from '../constants/testIds';
//   <TouchableOpacity testID={LOGIN.submitButton} onPress={...} />
//   <TextInput testID={LOGIN.emailInput} ... />
//
// Convention:
//   - Keys are camelCase.
//   - Values use kebab-case in the format `<feature>-<element>`
//     or `<feature>-<element>-<qualifier>` when an element repeats.
//
// Examples: 'login-submit-button', 'cart-quantity-input',
// 'product-card-image'.

export const LOGIN = {
  emailInput: 'login-email-input',
  passwordInput: 'login-password-input',
  submitButton: 'login-submit-button',
  forgotPasswordLink: 'login-forgot-password-link',
  registerLink: 'login-register-link',
};

export const REGISTER = {
  nameInput: 'register-name-input',
  emailInput: 'register-email-input',
  passwordInput: 'register-password-input',
  passwordConfirmInput: 'register-password-confirm-input',
  submitButton: 'register-submit-button',
  loginLink: 'register-login-link',
};

export const LOGOUT = {
  button: 'logout-button',
};
