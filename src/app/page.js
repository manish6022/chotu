import Card from "@/components/Card";
import { foodItems } from "@/data/foodItems";

export default function Home() {
  return (
    <main>
      <section className="cards">
        {foodItems.map((item, index) => (
          <Card
            key={index}
            image={item.image}
            title={item.title}
            description={item.description}
            price={item.price}
          />
        ))}
      </section>
    </main>
  );
}
