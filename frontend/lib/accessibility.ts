/**
 * Accessibility utilities for WCAG 2.1 AA compliance
 */

// Helper function to generate proper ARIA attributes for form elements
export function getAriaAttributes(
  id: string,
  label?: string,
  error?: string,
  required?: boolean
) {
  const attrs: Record<string, string | boolean> = {
    id,
  };

  if (label) {
    attrs['aria-labelledby'] = `${id}-label`;
  }

  if (error) {
    attrs['aria-describedby'] = `${id}-error`;
    attrs['aria-invalid'] = true;
  }

  if (required) {
    attrs['aria-required'] = true;
  }

  return attrs;
}

// Helper function to generate proper labels
export function getLabelAttributes(id: string, text: string) {
  return {
    id: `${id}-label`,
    htmlFor: id,
    children: text,
  };
}

// Helper function to generate proper error message attributes
export function getErrorAttributes(id: string, error?: string) {
  if (!error) return {};

  return {
    id: `${id}-error`,
    role: 'alert',
    'aria-live': 'polite',
    children: error,
  };
}

// Helper function to check if an element is focusable
export function isFocusable(element: HTMLElement): boolean {
  if (element.hidden || element.getAttribute('aria-hidden') === 'true') {
    return false;
  }

  const focusableSelectors = [
    'a[href]',
    'button:not([disabled])',
    'input:not([disabled]):not([type="hidden"])',
    'select:not([disabled])',
    'textarea:not([disabled])',
    '[tabindex]:not([tabindex="-1"])',
  ];

  return focusableSelectors.some(selector => element.matches(selector));
}

// Helper function to manage focus trap for modals/dialogs
export function createFocusTrap(container: HTMLElement) {
  const focusableElements = container.querySelectorAll(
    'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
  ) as NodeListOf<HTMLElement>;

  const firstElement = focusableElements[0];
  const lastElement = focusableElements[focusableElements.length - 1];

  const handleTabKey = (e: KeyboardEvent) => {
    if (e.key !== 'Tab') return;

    if (e.shiftKey) {
      // Shift + Tab
      if (document.activeElement === firstElement) {
        lastElement.focus();
        e.preventDefault();
      }
    } else {
      // Tab
      if (document.activeElement === lastElement) {
        firstElement.focus();
        e.preventDefault();
      }
    }
  };

  document.addEventListener('keydown', handleTabKey);

  return () => {
    document.removeEventListener('keydown', handleTabKey);
  };
}