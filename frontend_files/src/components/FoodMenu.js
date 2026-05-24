import React, { useEffect, useState } from "react";
import axios from "axios";
import "./FoodMenu.css";

function FoodMenu() {
  const API_URL = "http://127.0.0.1:8000";

  const [foods, setFoods] = useState([]);

  const [id, setId] = useState("");
  const [name, setName] = useState("");
  const [ingredients, setIngredients] = useState("");
  const [price, setPrice] = useState("");
  const [quality, setQuality] = useState("");
  const [search, setSearch] = useState("");

  // FETCH DATA
  const fetchFoods = async () => {
    try {
      const response = await axios.get(`${API_URL}/items`);
      setFoods(response.data);
    } catch (error) {
      console.log("GET error:", error);
    }
  };

  useEffect(() => {
    fetchFoods();
  }, []);

  // ADD FOOD
  const addFood = async () => {
    try {
      await axios.post(`${API_URL}/items`, {
        id: Number(id),
        name,
        ingredients,
        price: Number(price),
        quality,
        actions: "none"   // ✅ FIX: required field added
      });

      fetchFoods();

      setId("");
      setName("");
      setIngredients("");
      setPrice("");
      setQuality("");
    } catch (error) {
      console.log("POST error:", error);
    }
  };

  // DELETE FOOD
  const deleteFood = async (foodId) => {
    try {
      await axios.delete(`${API_URL}/items/${foodId}`);
      fetchFoods();
    } catch (error) {
      console.log("DELETE error:", error);
    }
  };

  // EDIT FOOD
  const editFood = (food) => {
    setId(food.id);
    setName(food.name);
    setIngredients(food.ingredients);
    setPrice(food.price);
    setQuality(food.quality);
  };

  // UPDATE FOOD
  const updateFood = async () => {
    try {
      await axios.put(`${API_URL}/items/${id}`, {
        id: Number(id),
        name,
        ingredients,
        price: Number(price),
        quality,
        actions: "none"   // ✅ FIX
      });

      fetchFoods();

      setId("");
      setName("");
      setIngredients("");
      setPrice("");
      setQuality("");
    } catch (error) {
      console.log("PUT error:", error);
    }
  };

  // SEARCH
  const filteredFoods = foods.filter((food) =>
    food.name.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="main-container">

      {/* TOP BAR */}
      <div className="top-bar">
        <div className="count-box">
          Total : {foods.length}
        </div>

        <input
          type="text"
          placeholder="Search food..."
          className="search"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      {/* FORM SECTION */}
      <div className="top-section">

        <div className="form-container">
          <h2>Add Food Item</h2>

          <div className="form-grid">

            <input
              type="number"
              placeholder="ID"
              value={id}
              onChange={(e) => setId(e.target.value)}
            />

            <input
              type="text"
              placeholder="Food Name"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />

            <input
              type="text"
              placeholder="Ingredients"
              value={ingredients}
              onChange={(e) => setIngredients(e.target.value)}
            />

            <input
              type="number"
              placeholder="Price"
              value={price}
              onChange={(e) => setPrice(e.target.value)}
            />

            <input
              type="text"
              placeholder="Quality"
              value={quality}
              onChange={(e) => setQuality(e.target.value)}
            />
          </div>

          <div className="button-group">
            <button onClick={addFood}>Add Food</button>
            <button className="update-btn" onClick={updateFood}>
              Update
            </button>
          </div>
        </div>

        <div className="banner">
          <h1>Aunty's Kitchen</h1>
          <p>Delicious homemade food with quality ingredients.</p>
        </div>

      </div>

      {/* TABLE */}
      <div className="table-container">

        <h2>Food Menu</h2>

        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>NAME</th>
              <th>INGREDIENTS</th>
              <th>PRICE</th>
              <th>QUALITY</th>
              <th>ACTIONS</th>
            </tr>
          </thead>

          <tbody>
            {filteredFoods.map((food) => (
              <tr key={food.id}>
                <td>{food.id}</td>
                <td>{food.name}</td>
                <td>{food.ingredients}</td>
                <td>₹{food.price}</td>
                <td>{food.quality}</td>

                <td>
                  <button
                    className="edit-btn"
                    onClick={() => editFood(food)}
                  >
                    Edit
                  </button>

                  <button
                    className="delete-btn"
                    onClick={() => deleteFood(food.id)}
                  >
                    Delete
                  </button>
                </td>
              </tr>
            ))}
          </tbody>

        </table>
      </div>
    </div>
  );
}

export default FoodMenu;