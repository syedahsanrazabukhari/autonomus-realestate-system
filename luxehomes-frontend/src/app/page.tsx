import HeroSection from '@/components/layout/HeroSection';
import FeaturedProperties from '@/components/property/FeaturedProperties';
import AICallToAction from '@/components/layout/AICallToAction';
import Testimonials from '@/components/layout/Testimonials';

export default function Home() {
  return (
    <div className="flex flex-col w-full">
      <HeroSection />
      <FeaturedProperties />
      <AICallToAction />
      <Testimonials />
    </div>
  );
}
