import { useState } from "react";
import { Link, NavLink } from "react-router-dom";
import { ArrowUpRight, Menu, Sparkles } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet";

const LOGO_URL = "https://customer-assets-jt897jd0.emergentagent.net/job_22908908-6bba-4480-8447-44176f0b6e4e/artifacts/de410bd63fa79c14_nuvia-institute-logo.PNG";
const links = [
  { to: "/", label: "Home" },
  { to: "/#modules", label: "Decision Lab" },
  { to: "/miller/discover", label: "My Learning" },
];

export default function BrandHeader() {
  const [open, setOpen] = useState(false);
  return (
    <header data-testid="brand-header" className="sticky top-0 z-50 border-b border-white/10 bg-[#08213a]/95 text-white shadow-lg shadow-[#08213a]/10 backdrop-blur-xl">
      <div className="mx-auto flex h-[72px] max-w-[1480px] items-center justify-between px-5 sm:px-8 lg:px-12">
        <Link to="/" data-testid="brand-logo-link" className="flex items-center gap-3 transition-transform duration-200 hover:scale-[1.02]">
          <img data-testid="brand-logo-image" src={LOGO_URL} alt="NUVIA Institute" className="h-11 w-auto object-contain brightness-125" />
          <span data-testid="brand-header-divider" className="hidden h-7 w-px bg-white/20 sm:block" />
          <span data-testid="brand-header-title" className="hidden font-heading text-sm font-semibold tracking-[0.18em] text-[#d9f7f8] sm:block">DECISION LAB</span>
        </Link>
        <nav data-testid="desktop-navigation" className="hidden items-center gap-8 md:flex">
          {links.map((link) => (
            <NavLink key={link.label} to={link.to} data-testid={`nav-${link.label.toLowerCase().replaceAll(" ", "-")}-link`} className={({ isActive }) => `relative py-2 text-sm font-semibold transition-colors duration-200 ${isActive ? "text-[#62e4e8]" : "text-white/70 hover:text-white"}`}>
              {link.label}
              {link.label === "Decision Lab" && <span data-testid="decision-lab-active-marker" className="absolute inset-x-0 -bottom-1 h-0.5 rounded-full bg-[#e6b84a]" />}
            </NavLink>
          ))}
          <div data-testid="header-learning-status" className="flex items-center gap-2 rounded-full border border-white/15 bg-white/10 px-3 py-1.5 text-xs font-semibold text-white/80"><Sparkles size={13} className="text-[#e6b84a]" /> Explore</div>
        </nav>
        <Sheet open={open} onOpenChange={setOpen}>
          <SheetTrigger render={<Button data-testid="mobile-navigation-button" variant="ghost" size="icon" className="text-white hover:bg-white/10 md:hidden" />}><Menu /></SheetTrigger>
          <SheetContent data-testid="mobile-navigation-panel" side="right" className="border-[#163c5d] bg-[#08213a] text-white">
            <SheetHeader><SheetTitle data-testid="mobile-navigation-title" className="text-left text-white">NUVIA Decision Lab</SheetTitle></SheetHeader>
            <div data-testid="mobile-navigation-links" className="mt-8 grid gap-3">
              {links.map((link) => <Link key={link.label} to={link.to} onClick={() => setOpen(false)} data-testid={`mobile-${link.label.toLowerCase().replaceAll(" ", "-")}-link`} className="flex items-center justify-between rounded-xl border border-white/10 px-4 py-4 text-sm font-semibold hover:bg-white/10">{link.label}<ArrowUpRight size={16} /></Link>)}
            </div>
          </SheetContent>
        </Sheet>
      </div>
    </header>
  );
}