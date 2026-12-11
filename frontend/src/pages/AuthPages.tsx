import { SignIn, SignUp } from "@clerk/react";
import BrandHeader from "@/components/BrandHeader";

function AuthShell({ mode }: { mode: "in" | "up" }) {
  return (
    <div data-testid={`auth-page-sign-${mode}`} className="min-h-screen bg-[#f4f8fa]">
      <BrandHeader />
      <main className="mx-auto grid min-h-[calc(100vh-72px)] max-w-[1480px] lg:grid-cols-[1fr_1fr]">
        <section data-testid="auth-side-panel" className="relative hidden flex-col justify-end overflow-hidden bg-[#0b2846] p-12 text-white lg:flex">
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_20%_20%,rgba(101,230,232,0.18),transparent_55%)]" />
          <div className="relative">
            <div className="text-xs font-bold uppercase tracking-[0.22em] text-[#65e6e8]">NUVIA Decision Lab</div>
            <h1 data-testid="auth-side-title" className="mt-4 max-w-md font-heading text-4xl font-semibold leading-tight">Learning to think about risk.</h1>
            <p data-testid="auth-side-copy" className="mt-4 max-w-md text-sm leading-7 text-white/70">Your account keeps every conversation, discovered fact and learning report across all 19 labs — on any device.</p>
          </div>
        </section>
        <section className="flex items-center justify-center px-4 py-12">
          {mode === "in"
            ? <SignIn routing="path" path="/sign-in" signUpUrl="/sign-up" withSignUp />
            : <SignUp routing="path" path="/sign-up" signInUrl="/sign-in" />}
        </section>
      </main>
    </div>
  );
}

export const SignInPage = () => <AuthShell mode="in" />;
export const SignUpPage = () => <AuthShell mode="up" />;
