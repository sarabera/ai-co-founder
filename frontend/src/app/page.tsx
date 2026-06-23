import Link from 'next/link'

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Navigation */}
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <span className="text-2xl font-bold text-indigo-600">AI Co-Founder</span>
            </div>
            <div className="flex items-center space-x-4">
              <Link href="/login" className="text-gray-600 hover:text-gray-900">
                Login
              </Link>
              <Link
                href="/register"
                className="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700"
              >
                Get Started
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-20 pb-16">
        <div className="text-center">
          <h1 className="text-5xl font-extrabold text-gray-900 sm:text-6xl">
            Your AI-Powered
            <span className="text-indigo-600"> Founding Team</span>
          </h1>
          <p className="mt-6 text-xl text-gray-600 max-w-3xl mx-auto">
            Transform your startup idea into a real business with intelligent AI agents
            that act as your CEO, Market Researcher, Product Manager, and more.
          </p>
          <div className="mt-10 flex justify-center gap-4">
            <Link
              href="/register"
              className="bg-indigo-600 text-white px-8 py-3 rounded-lg text-lg font-semibold hover:bg-indigo-700"
            >
              Start Free Trial
            </Link>
            <Link
              href="#features"
              className="bg-white text-indigo-600 px-8 py-3 rounded-lg text-lg font-semibold hover:bg-gray-50 border border-indigo-600"
            >
              Learn More
            </Link>
          </div>
        </div>
      </div>

      {/* Features Section */}
      <div id="features" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <h2 className="text-3xl font-bold text-center text-gray-900 mb-12">
          Meet Your AI Founding Team
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          <FeatureCard
            icon="🎯"
            title="CEO Strategy Agent"
            description="Strategic guidance, goal setting, and founder-level decision making"
          />
          <FeatureCard
            icon="📊"
            title="Market Research Agent"
            description="Industry analysis, competitor research, and market opportunity identification"
          />
          <FeatureCard
            icon="🚀"
            title="Product Manager Agent"
            description="Product requirements, feature prioritization, and MVP planning"
          />
          <FeatureCard
            icon="💼"
            title="Business Model Agent"
            description="Business model design, pricing strategy, and revenue planning"
          />
          <FeatureCard
            icon="📢"
            title="Marketing Agent"
            description="Marketing strategy, content ideas, and launch campaign planning"
          />
          <FeatureCard
            icon="⚙️"
            title="Technical Architect Agent"
            description="Technology stack recommendations and system architecture design"
          />
        </div>
      </div>

      {/* How It Works */}
      <div className="bg-white py-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-3xl font-bold text-center text-gray-900 mb-12">
            How It Works
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <StepCard
              step="1"
              title="Share Your Idea"
              description="Tell us about your startup idea and vision"
            />
            <StepCard
              step="2"
              title="AI Analysis"
              description="Our AI agents analyze your idea from multiple angles"
            />
            <StepCard
              step="3"
              title="Get Your Plan"
              description="Receive comprehensive reports and actionable plans"
            />
            <StepCard
              step="4"
              title="Launch & Grow"
              description="Execute your plan with ongoing AI guidance"
            />
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <p>&copy; 2024 AI Startup Co-Founder. All rights reserved.</p>
        </div>
      </footer>
    </div>
  )
}

function FeatureCard({ icon, title, description }: { icon: string; title: string; description: string }) {
  return (
    <div className="bg-white p-6 rounded-xl shadow-md hover:shadow-lg transition-shadow">
      <div className="text-4xl mb-4">{icon}</div>
      <h3 className="text-xl font-semibold text-gray-900 mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  )
}

function StepCard({ step, title, description }: { step: string; title: string; description: string }) {
  return (
    <div className="text-center">
      <div className="bg-indigo-600 text-white w-12 h-12 rounded-full flex items-center justify-center text-xl font-bold mx-auto mb-4">
        {step}
      </div>
      <h3 className="text-lg font-semibold text-gray-900 mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  )
}
