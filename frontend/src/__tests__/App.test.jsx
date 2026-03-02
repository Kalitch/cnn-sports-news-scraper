import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import App from '../App';

// mock fetch globally
beforeEach(() => {
  global.fetch = jest.fn();
});

afterEach(() => {
  jest.resetAllMocks();
});

test('renders header and handles empty article list', async () => {
  // mock a successful paginated response with zero results
  global.fetch.mockResolvedValueOnce({
    ok: true,
    status: 200,
    json: () => Promise.resolve({ count: 0, next: null, previous: null, results: [] }),
  });

  render(<App />);

  // header should appear immediately
  expect(screen.getByText(/Sports Today/i)).toBeInTheDocument();
  expect(screen.getByText(/Latest headlines from CNN Sports/i)).toBeInTheDocument();

  // wait for the "no articles" message
  await waitFor(() => {
    expect(screen.getByText(/No articles found/i)).toBeInTheDocument();
  });

  // pagination controls should not appear
  expect(screen.queryByText(/Page/i)).not.toBeInTheDocument();
});

// test that pagination controls appear when there are multiple pages
test('displays pagination controls when results span multiple pages', async () => {
  const items = Array.from({ length: 20 }, (_, i) => ({
    title: `Title ${i}`,
    link: '#',
    publication_date: '2026-03-02T10:00:00Z',
    image_url: `https://example.com/img${i}.jpg`,
  }));

  global.fetch.mockResolvedValueOnce({
    ok: true,
    status: 200,
    json: () => Promise.resolve({
      count: 21,
      next: 'http://localhost:8000/api/sports/today/?page=2',
      previous: null,
      results: items,
    }),
  });

  render(<App />);

  await waitFor(() => {
    expect(screen.getByText(/Page 1 of 2/i)).toBeInTheDocument();
  });

  expect(screen.getByText(/Next/i)).toBeEnabled();
  // images should render
  expect(screen.getAllByRole('img').length).toBe(20);
});