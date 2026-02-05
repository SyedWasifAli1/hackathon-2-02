"use client";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { useRouter } from "next/navigation";
import { useState } from "react";

export function LoginForm() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Basic validation
    if (!email || !password) {
      setError("Please fill in all fields");
      return;
    }

    try {
      // This is a placeholder - in a real implementation, you'd use Better Auth here
      // For now, we'll simulate authentication
      console.log("Login attempt with:", { email, password });

      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 500));

      // Simulate successful login
      // In a real implementation, this would involve calling Better Auth
      localStorage.setItem("isLoggedIn", "true");
      localStorage.setItem("userEmail", email);

      // Redirect to dashboard
      router.push("/dashboard");
      router.refresh();
    } catch (err) {
      setError("Invalid credentials. Please try again.");
      console.error("Login error:", err);
    }
  };

  return (
    <Card className="border-[#d4e4f7] bg-[#fafafa]">
      <CardHeader className="space-y-1">
        <CardTitle className="text-2xl text-[#4a6fa5]">Sign in</CardTitle>
        <CardDescription>
          Enter your credentials to access your account
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit}>
          {error && (
            <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-md text-sm">
              {error}
            </div>
          )}

          <div className="space-y-4">
            <div>
              <label htmlFor="email" className="text-sm font-medium text-[#171717]">
                Email
              </label>
              <Input
                id="email"
                type="email"
                placeholder="name@example.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="mt-1 border-[#d4e4f7] focus:border-[#4a6fa5]"
              />
            </div>

            <div>
              <label htmlFor="password" className="text-sm font-medium text-[#171717]">
                Password
              </label>
              <Input
                id="password"
                type="password"
                placeholder="••••••••"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="mt-1 border-[#d4e4f7] focus:border-[#4a6fa5]"
              />
            </div>

            <div className="flex items-center justify-between">
              <div className="flex items-center">
                <input
                  id="remember-me"
                  type="checkbox"
                  className="h-4 w-4 text-[#4a6fa5] focus:ring-[#4a6fa5] border-[#d4e4f7]"
                />
                <label htmlFor="remember-me" className="ml-2 block text-sm text-[#171717]">
                  Remember me
                </label>
              </div>

              <a href="#" className="text-sm text-[#4a6fa5] hover:underline">
                Forgot password?
              </a>
            </div>
          </div>

          <Button type="submit" className="w-full mt-6 bg-[#4a6fa5] hover:bg-[#3a5a85] text-[#fafafa]">
            Sign in
          </Button>
        </form>
      </CardContent>
      <CardFooter className="flex justify-center">
        <p className="text-xs text-[#4a6fa5]">
          By signing in, you agree to our Terms of Service and Privacy Policy
        </p>
      </CardFooter>
    </Card>
  );
}