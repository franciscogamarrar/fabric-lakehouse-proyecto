import { Activity, BriefcaseBusiness, Home, LayoutDashboard, Moon, Sun } from 'lucide-react';
import type { ReactNode } from 'react';

import { useTheme } from '@/hooks/theme.context';
import { cn } from '@/lib/utils';

export type PageId = 'home' | 'executive' | 'portfolio' | 'operations';

const NAV: { id: PageId; label: string; number: string; icon: typeof Home }[] = [
  { id: 'home', label: 'Home & guide', number: '00', icon: Home },
  { id: 'executive', label: 'Executive summary', number: '01', icon: LayoutDashboard },
  { id: 'portfolio', label: 'Portfolio', number: '02', icon: BriefcaseBusiness },
  { id: 'operations', label: 'Operations', number: '03', icon: Activity },
];

export function ReportShell({
  page,
  onNavigate,
  children,
}: {
  page: PageId;
  onNavigate: (page: PageId) => void;
  children: ReactNode;
}) {
  const { isDark, toggleTheme } = useTheme();

  return (
    <div className="min-h-full lg:grid lg:grid-cols-[16rem_minmax(0,1fr)]">
      <aside className="flex flex-col gap-400 border-b bg-primary p-400 text-primary-foreground dark:bg-card dark:text-card-foreground lg:sticky lg:top-0 lg:h-screen lg:border-r lg:border-b-0 lg:p-600">
        <div className="flex items-center justify-between gap-300">
          <div className="min-w-0">
            <p className="font-heading text-500 leading-500 font-semibold">Smart Device</p>
            <p className="truncate text-200 uppercase tracking-widest opacity-75">Executive report</p>
          </div>
          <ThemeButton isDark={isDark} onToggle={toggleTheme} className="lg:hidden" />
        </div>
        <div className="hidden h-100 w-12 rounded-full bg-gold lg:block" aria-hidden />

        <nav aria-label="Report pages" className="-mx-100 overflow-x-auto pb-100 [scrollbar-width:thin] lg:mx-0 lg:overflow-visible lg:pb-0">
          <ul className="flex gap-100 px-100 lg:flex-col lg:px-0">
            {NAV.map((item) => {
              const active = item.id === page;
              const Icon = item.icon;
              return (
                <li key={item.id} className="shrink-0">
                  <button
                    type="button"
                    onClick={() => onNavigate(item.id)}
                    aria-current={active ? 'page' : undefined}
                    className={cn(
                      'flex w-full items-center gap-300 whitespace-nowrap rounded-lg px-300 py-200 text-left text-300 font-semibold transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold',
                      active
                        ? 'bg-gold text-gold-foreground'
                        : 'opacity-80 hover:bg-primary-foreground/10 hover:opacity-100 dark:hover:bg-accent'
                    )}
                  >
                    <Icon className="icon-size-200 shrink-0" aria-hidden />
                    <span className="hidden tabular-nums opacity-70 sm:inline">{item.number}</span>
                    <span>{item.label}</span>
                  </button>
                </li>
              );
            })}
          </ul>
        </nav>

        <div className="mt-auto hidden flex-col gap-300 lg:flex">
          <p className="text-200 leading-200 opacity-75">Source: sm_smart_device_wh · live data</p>
          <ThemeButton isDark={isDark} onToggle={toggleTheme} />
        </div>
      </aside>

      <main className="min-w-0 px-400 py-600 sm:px-600 lg:px-800 lg:py-800">
        <div className="mx-auto w-full max-w-7xl">{children}</div>
      </main>
    </div>
  );
}

function ThemeButton({
  isDark,
  onToggle,
  className,
}: {
  isDark: boolean;
  onToggle: () => void;
  className?: string;
}) {
  const label = isDark ? 'Switch to light mode' : 'Switch to dark mode';
  return (
    <button
      type="button"
      onClick={onToggle}
      aria-label={label}
      title={label}
      className={cn(
        'inline-flex items-center gap-200 rounded-lg border border-current/30 px-300 py-200 text-300 font-semibold hover:bg-primary-foreground/10 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold dark:hover:bg-accent',
        className
      )}
    >
      {isDark ? <Sun className="icon-size-200" aria-hidden /> : <Moon className="icon-size-200" aria-hidden />}
      <span className="hidden lg:inline">{isDark ? 'Light mode' : 'Dark mode'}</span>
    </button>
  );
}

