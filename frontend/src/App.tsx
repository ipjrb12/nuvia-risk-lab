import { useEffect } from "react";
import { Routes, Route, useLocation } from "react-router-dom";
import Home from "@/pages/Home";
import Section from "@/pages/Section";
import MillerLevel from "@/pages/MillerLevel";
import Account from "@/pages/Account";
import AdminUsers from "@/pages/AdminUsers";
import { SignInPage, SignUpPage } from "@/pages/AuthPages";
import { Toaster } from "@/components/ui/sonner";

// One <Route> per page in src/pages; BrowserRouter already wraps this in main.tsx.
function ScrollToTop() {
  const { pathname, hash } = useLocation();
  useEffect(() => {
    if (hash) document.getElementById(hash.slice(1))?.scrollIntoView();
    else window.scrollTo(0, 0);
  }, [pathname, hash]);
  return null;
}

export default function App() {
  return (
    <>
      <ScrollToTop />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/sections/:slug" element={<Section />} />
        <Route path="/miller/:mode" element={<MillerLevel />} />
        <Route path="/sign-in/*" element={<SignInPage />} />
        <Route path="/sign-up/*" element={<SignUpPage />} />
        <Route path="/account" element={<Account />} />
        <Route path="/admin/users" element={<AdminUsers />} />
      </Routes>
      <Toaster />
    </>
  );
}
