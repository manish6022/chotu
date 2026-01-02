const Card = ({ image, title, description, price }) => {
  return (
    <div className="card">
      <div className="img__container">
        {/* Using standard img tag for now to match original CSS behavior easily, or stick to Next Image with fill */}
        <img src={image} alt={title} />
      </div>
      <div className="card__content">
        <p className="card__header">
          {title}
        </p>
        <div className="card__info">
          <p className="sub__heading">
            {description}
          </p>
          <p className="price sub__heading">
            {price}
          </p>
        </div>
      </div>
    </div>
  );
};

export default Card;
