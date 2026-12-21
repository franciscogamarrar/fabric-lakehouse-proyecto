//-----------------------------------------------------------------------
// <copyright company="Microsoft Corporation">
//        Copyright (c) Microsoft Corporation.  All rights reserved.
//        Licensed under the MIT license. See LICENSE file in the project root for full license information.
// </copyright>
//-----------------------------------------------------------------------

import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';

import App from '@/App';

describe('App', () => {
  it('opens on the home page with the usage guide', () => {
    window.location.hash = '';
    render(<App />);
    expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent('Executive and operational report');
    expect(screen.getByRole('heading', { name: 'How to use this report' })).toBeInTheDocument();
  });

  it('lists the home page and the three report pages in navigation', () => {
    window.location.hash = '';
    render(<App />);
    const nav = screen.getByRole('navigation', { name: 'Report pages' });
    for (const label of ['Home & guide', 'Executive summary', 'Portfolio', 'Operations']) {
      expect(nav).toHaveTextContent(label);
    }
  });
});
