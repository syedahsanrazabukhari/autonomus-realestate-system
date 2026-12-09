# Frontend Folder Structure

## Root Structure

src/
 ├── app/
 ├── components/
 ├── hooks/
 ├── lib/
 ├── services/
 ├── store/
 ├── styles/
 ├── types/
 └── utils/

## Components Structure

components/
 ├── layout/
 ├── ui/
 ├── property/
 ├── chatbot/
 ├── admin/
 └── analytics/

## Rules
- No business logic inside UI components
- Shared hooks inside hooks/
- All API logic inside services/