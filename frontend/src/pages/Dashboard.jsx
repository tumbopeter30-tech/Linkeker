import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import useAuthStore from '../services/authStore';
import ContentUpload from '../components/ContentUpload';
import ContentGallery from '../components/ContentGallery';
import ScheduleView from '../components/ScheduleView';

export default function Dashboard() {
  const navigate = useNavigate();
  const user = useAuthStore((state) => state.user);
  const logout = useAuthStore((state) => state.logout);
  const [activeTab, setActiveTab] = useState('contents');

  useEffect(() => {
    if (!user) {
      navigate('/login');
    }
  }, [user, navigate]);

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <h1 className="text-3xl font-bold text-gray-900">Content Platform</h1>
            <div className="flex items-center gap-4">
              <span className="text-gray-700">{user?.full_name || user?.username}</span>
              <button
                onClick={handleLogout}
                className="bg-red-500 text-white px-4 py-2 rounded-lg hover:bg-red-600 transition"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Navigation Tabs */}
      <div className="border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <nav className="flex gap-4">
            <button
              onClick={() => setActiveTab('contents')}
              className={`py-3 px-4 border-b-2 font-medium text-sm ${
                activeTab === 'contents'
                  ? 'border-purple-600 text-purple-600'
                  : 'border-transparent text-gray-600 hover:text-gray-900'
              }`}
            >
              📸 My Contents
            </button>
            <button
              onClick={() => setActiveTab('schedule')}
              className={`py-3 px-4 border-b-2 font-medium text-sm ${
                activeTab === 'schedule'
                  ? 'border-purple-600 text-purple-600'
                  : 'border-transparent text-gray-600 hover:text-gray-900'
              }`}
            >
              📅 Schedule
            </button>
            <button
              onClick={() => setActiveTab('templates')}
              className={`py-3 px-4 border-b-2 font-medium text-sm ${
                activeTab === 'templates'
                  ? 'border-purple-600 text-purple-600'
                  : 'border-transparent text-gray-600 hover:text-gray-900'
              }`}
            >
              🎨 Templates
            </button>
          </nav>
        </div>
      </div>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {activeTab === 'contents' && <ContentUpload />}
        {activeTab === 'schedule' && <ScheduleView />}
        {activeTab === 'templates' && (
          <div className="text-center text-gray-500 py-10">
            <p className="text-lg">Template management coming soon</p>
          </div>
        )}
      </main>
    </div>
  );
}
