import { NextRequest } from 'next/server';
import { NextResponse } from 'next/server';

export async function GET(request: NextRequest) {
  try {
    // Extract the token from the Authorization header
    const authHeader = request.headers.get('authorization');
    if (!authHeader || !authHeader.startsWith('Bearer ')) {
      return NextResponse.json(
        { error: 'Authorization header missing or invalid' },
        { status: 401 }
      );
    }

    const token = authHeader.substring(7); // Remove 'Bearer ' prefix

    // In a real app, you would validate the JWT token here
    // For this mock, we'll just decode our mock token structure

    try {
      // Decode the payload part of our mock JWT
      const tokenParts = token.split('.');
      if (tokenParts.length !== 3) {
        return NextResponse.json(
          { error: 'Invalid token format' },
          { status: 401 }
        );
      }

      // Decode the payload (second part)
      const payloadBase64 = tokenParts[1].replace(/-/g, '+').replace(/_/g, '/');
      const payloadJson = Buffer.from(payloadBase64, 'base64').toString('utf8');
      const payload = JSON.parse(payloadJson);

      // Check if token is expired
      const currentTime = Math.floor(Date.now() / 1000);
      if (payload.exp && payload.exp < currentTime) {
        return NextResponse.json(
          { error: 'Token expired' },
          { status: 401 }
        );
      }

      // Return user data from the token
      return NextResponse.json({
        user: {
          id: payload.user_id,
          email: payload.email,
          name: payload.name,
        },
        expiresAt: new Date(payload.exp * 1000).toISOString(),
        token: token
      });

    } catch (decodeError) {
      console.error('Token decode error:', decodeError);
      return NextResponse.json(
        { error: 'Invalid token' },
        { status: 401 }
      );
    }

  } catch (error) {
    console.error('Session error:', error);
    return NextResponse.json(
      {
        error: 'An error occurred while getting session',
        message: 'Session retrieval failed'
      },
      { status: 500 }
    );
  }
}