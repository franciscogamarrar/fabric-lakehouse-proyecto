//-----------------------------------------------------------------------
// <copyright company="Microsoft Corporation">
//        Copyright (c) Microsoft Corporation.  All rights reserved.
//        Licensed under the MIT license. See LICENSE file in the project root for full license information.
// </copyright>
//-----------------------------------------------------------------------

import { useCallback, useEffect, useState } from 'react';

import { ReportShell, type PageId } from '@/components/report/shell';
import { ExecutivePage } from '@/pages/executive-page';
import { HomePage } from '@/pages/home-page';
import { OperationsPage } from '@/pages/operations-page';
import { PortfolioPage } from '@/pages/portfolio-page';

const PAGES: readonly PageId[] = ['home', 'executive', 'portfolio', 'operations'];

function pageFromHash(): PageId {
  const hash = window.location.hash.replace(/^#\/?/, '');
  return (PAGES as readonly string[]).includes(hash) ? (hash as PageId) : 'home';
}

function App() {
  const [page, setPage] = useState<PageId>(pageFromHash);

  useEffect(() => {
    const onHashChange = () => setPage(pageFromHash());
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, []);

  const navigate = useCallback((next: PageId) => {
    if (next !== pageFromHash()) window.location.hash = `/${next}`;
    setPage(next);
    window.scrollTo({ top: 0 });
  }, []);

  return (
    <ReportShell page={page} onNavigate={navigate}>
      {page === 'home' && <HomePage onNavigate={navigate} />}
      {page === 'executive' && <ExecutivePage />}
      {page === 'portfolio' && <PortfolioPage />}
      {page === 'operations' && <OperationsPage />}
    </ReportShell>
  );
}

export default App;
