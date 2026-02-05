import { NextRequest } from 'next/server';
import { NextResponse } from 'next/server';

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const { email, password, name } = body;

    // Basic validation
    if (!email || !password) {
      return NextResponse.json(
        { error: 'Email and password are required' },
        { status: 400 }
      );
    }

    // Basic email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
      return NextResponse.json(
        { error: 'Invalid email format' },
        { status: 400 }
      );
    }

    // In a real implementation, you would create a user in your database
    // For this mock implementation, we'll simulate successful registration
    // and generate a JWT token

    // Mock user data
    const mockUserId = Date.now().toString(); // This would come from your database
    const mockUserData = {
      id: mockUserId,
      email: email,
      name: name || email.split('@')[0], // Use provided name or derive from email
    };

    // In a real app, you would generate a proper JWT using a library like jsonwebtoken
    // For this mock, we'll create a simple payload and encode it
    const tokenPayload = {
      user_id: mockUserId,
      email: email,
      name: mockUserData.name,
      exp: Math.floor(Date.now() / 1000) + (60 * 60 * 24), // Expires in 24 hours
      iat: Math.floor(Date.now() / 1000), // Issued at
    };

    // Create a mock JWT (header.payload.signature format)
    // This is for demonstration only - not secure for production
    const header = Buffer.from(JSON.stringify({ alg: 'HS256', typ: 'JWT' })).toString('base64url');
    const payload = Buffer.from(JSON.stringify(tokenPayload)).toString('base64url');

    // In a real app, you'd sign with a secret key
    // For this mock, we'll use a dummy signature
    const signature = 'mock_signature_for_demo_purposes';

    const token = `${header}.${payload}.${signature}`;

    // Return success response with token
    return NextResponse.json({
      success: true,
      token: token,
      user: mockUserData,
      message: 'Registration successful'
    });

  } catch (error) {
    console.error('Registration error:', error);
    return NextResponse.json(
      {
        success: false,
        error: 'An error occurred during registration',
        message: 'Registration failed'
      },
      { status: 500 }
    );
  }
}