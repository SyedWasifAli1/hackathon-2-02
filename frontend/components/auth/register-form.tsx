"use client";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { useRouter } from "next/navigation";
import { useState } from "react";

export function RegisterForm() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Basic validation
    if (!name || !email || !password || !confirmPassword) {
      setError("Please fill in all fields");
      return;
    }

    if (password !== confirmPassword) {
      setError("Passwords do not match");
      return;
    }

    if (password.length < 6) {
      setError("Password must be at least 6 characters");
      return;
    }

    try {
      // This is a placeholder - in a real implementation, you'd use Better Auth here
      // For now, we'll simulate registration
      console.log("Registration attempt with:", { name, email, password });

      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 500));

      // Simulate successful registration and login
      // In a real implementation, this would involve calling Better Auth
      localStorage.setItem("isLoggedIn", "true");
      localStorage.setItem("userEmail", email);
      localStorage.setItem("userName", name);

      // Redirect to dashboard
      router.push("/dashboard");
      router.refresh();
    } catch (err) {
      setError("Registration failed. Please try again.");
      console.error("Registration error:", err);
    }
  };

  return (
    <Card className="border-[#d4e4f7] bg-[#fafafa]">
      <CardHeader className="space-y-1">
        <CardTitle className="text-2xl text-[#4a6fa5]">Create account</CardTitle>
        <CardDescription>
          Enter your details to create an account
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
              <label htmlFor="name" className="text-sm font-medium text-[#171717]">
                Full Name
              </label>
              <Input
                id="name"
                type="text"
                placeholder="John Doe"
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="mt-1 border-[#d4e4f7] focus:border-[#4a6fa5]"
              />
            </div>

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

            <div>
              <label htmlFor="confirmPassword" className="text-sm font-medium text-[#171717]">
                Confirm Password
              </label>
              <Input
                id="confirmPassword"
                type="password"
                placeholder="••••••••"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                className="mt-1 border-[#d4e4f7] focus:border-[#4a6fa5]"
              />
            </div>
          </div>

          <Button type="submit" className="w-full mt-6 bg-[#4a6fa5] hover:bg-[#3a5a85] text-[#fafafa]">
            Create account
          </Button>
        </form>
      </CardContent>
      <CardFooter className="flex justify-center">
        <p className="text-xs text-[#4a6fa5]">
          By creating an account, you agree to our Terms of Service and Privacy Policy
        </p>
      </CardFooter>
    </Card>
  );
}