export interface AuthProvider {
    isAuthenticated(): boolean;
    signIn(credentials: any): Promise<boolean>;
    signOut(): Promise<boolean>;
    getToken(): string | null;
    getUserId(): string | null;
}

export class StubAuthProvider implements AuthProvider {
    private _isAuthenticated: boolean = false;
    private _token: string | null = null;
    private _userId: string | null = null;

    isAuthenticated(): boolean {
        return this._isAuthenticated;
    }

    async signIn(credentials: any): Promise<boolean> {
        // Simulate API call
        return new Promise(resolve => {
            setTimeout(() => {
                if (credentials.username === "user" && credentials.password === "pass") {
                    this._isAuthenticated = true;
                    this._token = "mock-jwt-token";
                    this._userId = "mock-user-id";
                    resolve(true);
                } else {
                    resolve(false);
                }
            }, 500);
        });
    }

    async signOut(): Promise<boolean> {
        return new Promise(resolve => {
            setTimeout(() => {
                this._isAuthenticated = false;
                this._token = null;
                this._userId = null;
                resolve(true);
            }, 200);
        });
    }

    getToken(): string | null {
        return this._token;
    }

    getUserId(): string | null {
        return this._userId;
    }
}

// You can later swap StubAuthProvider with a real implementation
// export const authProvider: AuthProvider = new StubAuthProvider();
